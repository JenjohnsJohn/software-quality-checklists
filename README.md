# software-quality-checklists

List missing release checks for an application change.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Try `blockers({"tests":True}, True)` from app.py for a data migration. Attach review and restoration evidence before enabling deployment.

## Limitations

A small sample checklist. It relies on accurately reported results.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
