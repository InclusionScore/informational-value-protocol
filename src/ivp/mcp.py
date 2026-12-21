"""MCP 2025-11-25 tools-only stdio binding. No network/filesystem tools."""
import sys
from . import __version__
from .sdk import loads, dumps, validate, trace, compare, ProtocolError, MAX_BYTES

VERSION = '2025-11-25'
def object_schema(properties, required):
    return {'type':'object','properties':properties,'required':required,'additionalProperties':False}

TOOLS = [
    {'name':'ivp_validate', 'description':'Validate a supplied IVP bundle, not its financial truth.',
     'inputSchema':object_schema({'bundle':{'type':'object'}},['bundle'])},
    {'name':'ivp_trace','description':'Trace recorded contributions to an artifact in a supplied bundle.',
     'inputSchema':object_schema({'bundle':{'type':'object'},'artifact_id':{'type':'string'}},['bundle','artifact_id'])},
    {'name':'ivp_compare','description':'Compare scope and labels of two supplied assertions without ranking engines.',
     'inputSchema':object_schema({'bundle':{'type':'object'},'left_id':{'type':'string'},'right_id':{'type':'string'}},['bundle','left_id','right_id'])}
]
for tool in TOOLS:
    tool['annotations'] = {'readOnlyHint':True,'destructiveHint':False,'idempotentHint':True,'openWorldHint':False}

def error(id, code, message):
    return {'jsonrpc':'2.0','id':id,'error':{'code':code,'message':message}}

class Session:
    def __init__(self):
        self.initialized = False
        self.ready = False
    def handle(self, request):
        if not isinstance(request, dict) or request.get('jsonrpc') != '2.0' or not isinstance(request.get('method'), str):
            return error(None, -32600, 'Invalid Request')
        notification = 'id' not in request
        id = request.get('id')
        if isinstance(id, bool) or (id is not None and not isinstance(id, (str,int))):
            return error(None, -32600, 'Invalid Request ID')
        method, params = request['method'], request.get('params', {})
        if not isinstance(params, dict):
            return None if notification else error(id, -32602, 'Invalid params')
        if method == 'notifications/initialized' and notification:
            if self.initialized:
                self.ready = True
            return None
        if notification:
            return None
        if method == 'ping':
            result = {}
        elif method == 'initialize':
            if self.initialized:
                return error(id,-32600,'Already initialized')
            if not isinstance(params.get('protocolVersion'), str) or not isinstance(params.get('capabilities'),dict) or not isinstance(params.get('clientInfo'),dict) or not all(isinstance(params['clientInfo'].get(k),str) for k in ('name','version')):
                return error(id,-32602,'Invalid initialize params')
            self.initialized = True
            result = {'protocolVersion':VERSION,'capabilities':{'tools':{'listChanged':False}},'serverInfo':{'name':'ivp-reference','version':__version__},'instructions':'Untrusted metadata; recorded provenance is not proof of ownership or financial truth.'}
        elif not self.ready:
            return error(id,-32002,'Initialize and send notifications/initialized first')
        elif method == 'tools/list':
            if params:
                return error(id,-32602,'No pagination parameters supported')
            result = {'tools':TOOLS}
        elif method == 'tools/call':
            if set(params) - {'name','arguments','_meta'} or not isinstance(params.get('arguments',{}),dict):
                return error(id,-32602,'Invalid tool params')
            name, args = params.get('name'), params.get('arguments',{})
            tool = next((t for t in TOOLS if t['name'] == name),None)
            if not tool:
                return error(id,-32602,'Unknown tool')
            props = tool['inputSchema']['properties']
            if set(args) != set(props):
                return error(id,-32602,'Invalid tool arguments')
            if any(k != 'bundle' and not isinstance(v,str) for k,v in args.items()):
                return error(id,-32602,'Invalid tool arguments')
            try:
                if name == 'ivp_validate':
                    value = {'valid':True, 'bundle_id':validate(args['bundle'])['id']}
                elif name == 'ivp_trace':
                    value = trace(args['bundle'],args['artifact_id'])
                else:
                    value = compare(args['bundle'],args['left_id'],args['right_id'])
                result = {'content':[{'type':'text','text':dumps(value)}],'structuredContent':value,'isError':False}
            except ProtocolError:
                result = {'content':[{'type':'text','text':'Invalid IVP bundle or query; no financial truth was verified.'}],'isError':True}
        else:
            return error(id,-32601,'Method not found')
        return {'jsonrpc':'2.0','id':id,'result':result}

def serve(source, destination):
    session = Session()
    while True:
        line = source.readline(MAX_BYTES + 2)
        if not line:
            return
        if len(line) > MAX_BYTES + 1:
            destination.write(dumps(error(None,-32600,'Message size limit exceeded'))+'\n')
            destination.flush()
            return  # close oversized session; do not parse the remainder as requests
        try:
            request = loads(line.rstrip(b'\n'))
            response = session.handle(request)
            if response is not None:
                destination.write(dumps(response)+'\n')
                destination.flush()
        except ProtocolError:
            destination.write(dumps(error(None,-32700,'Parse error or input structure limit exceeded'))+'\n')
            destination.flush()

def main():
    serve(sys.stdin.buffer, sys.stdout)
if __name__ == '__main__':
    main()
