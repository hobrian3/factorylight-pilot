# FactoryLight shipping pilot

This disposable example uses synthetic orders only. It does not ship anything.

`shipping.py` reads one JSON value from standard input. It returns a JSON string.
Nonnegative integer totals below 5,000 cents cost shipping (`"paid"`).
Shipping is `"free"` at 5,000 cents or more. All other inputs return `"invalid"`.

## Verify a change

Use FactoryLight and Docker with the Python image pinned in `.factory/ci.toml` preloaded.
Run from the repository root. Set `PROFILE` to an absolute path outside this checkout.
Use `ci.toml` and its adjacent `shipping.json` from the same reviewed base revision, not the proposed change.

```sh
factory verify --repo . --json
factory verify --repo . --verification "$PROFILE" --json
```

The first command checks two ordinary orders. The second checks the CLI against five independent cases.
Both must pass. In a disposable copy, replacing `>=` with `>` should pass the first check but fail the second at exactly $50.
