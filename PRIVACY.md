# Privacy considerations

Use public, contextual-pseudonym or withheld actor declarations. Generate fresh random UUIDs for each sharing context; never hash emails/names as a substitute for privacy. The reference implementation generates random identifiers but does not operate an identity mapping service. An actor label and source URI can identify someone even when the ID is random. Withheld is a declared mode; it does not automatically redact earlier exports or guarantee unlinkability.

Do not include raw human contributions, customer/employee records or sensitive labels unless necessary and independently authorized. Evidence can stay in an access-controlled external repository; IVP need only carry an opaque reference. The reference tools do not fetch it. Public URIs may still leak document or participant identity. Strip sensitive locators/labels before building a shareable bundle; then revalidate the result.

The operator owns consent/lawful-basis checks, disclosure policy, retention, deletion, access logs and redress. A rights-status assertion is not consent evidence. Local SQLite files use0600 permissions where supported; no encryption or authentication service is implemented. Disk backups, journals and copied exports need separate protection. Revision history should not be used to retain personal data indefinitely: delete the entire local store/exports according to applicable obligations; no protocol-level erasure guarantee exists.

Demo actors, amounts and documents are synthetic. There is no telemetry, subscriber list, analytics, real worker identity or automatic network disclosure. No differential privacy, zero-knowledge proof, legal compliance certification or anonymity proof is claimed.
