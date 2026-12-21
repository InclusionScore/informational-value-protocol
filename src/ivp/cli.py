import argparse
import sys
from pathlib import Path
from .sdk import loads, dumps, validate, trace, Store, ProtocolError, MAX_BYTES

def main():
    p = argparse.ArgumentParser(description='IVP local reference CLI')
    p.add_argument('command', choices=['validate','trace','put','get'])
    p.add_argument('input', help='JSON path, or bundle ID for get')
    p.add_argument('--artifact')
    p.add_argument('--database', default='ivp.sqlite')
    a = p.parse_args()
    store = None
    try:
        if a.command == 'get':
            store = Store(a.database)
            result = store.get(a.input)
        else:
            with Path(a.input).open('rb') as f:
                bundle = validate(loads(f.read(MAX_BYTES + 1)))
            if a.command == 'validate':
                result = {'valid':True, 'bundle_id':bundle['id']}
            elif a.command == 'trace':
                result = trace(bundle, a.artifact)
            else:
                store = Store(a.database)
                result = {'inserted':store.put(bundle), 'bundle_id':bundle['id']}
        print(dumps(result))
        return 0
    except (ProtocolError, OSError) as exc:
        print('ivp: ' + str(exc), file=sys.stderr)
        return 2
    finally:
        if store:
            store.close()
if __name__ == '__main__':
    sys.exit(main())
