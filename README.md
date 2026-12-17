# UnlimitedBD Media Approval Gate

Created and owned by Shoukhin.

Bind explicit full-video and full-audio review attestations to the exact media digest and revision before allowing a release plan.

## Quick start

Python 3.10+; standard library only. Run the synthetic example:

```sh
python tool.py example.json
python -m unittest -v
```

## Example input

```json
{
  "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
  "revision": 2,
  "review": {
    "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
    "revision": 2,
    "video_complete": true,
    "audio_complete": true,
    "approved": true
  },
  "checks": {
    "rights": true,
    "technical": true
  },
  "correction_open": false
}
```

The JSON output is advisory; exit code 0 means the input was processed, not that the audit approved release. Evaluate the reported decision explicitly. Exit code 2 means invalid input.

## Scope and limitations

Evaluates supplied evidence only; does not authenticate reviewers, verify viewing, sign attestations or contact any service.

This standalone original community implementation has no production credentials, external API calls or private deployment data. It does not certify the private production system. All example identifiers and digests are synthetic.

## Search topics

#MediaReview #ApprovalGates #ReleaseEngineering #ContentCreation #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
