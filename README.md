# HWTTP

Run:

```bash
FLASK_ENV=development poetry run flask run -p 8080 --cert fullchain.pem --key privkey.pem
```

Obtain certificates (optional) with Certbot and edit `/etc/hosts` to
point your domain at localhost. If not using TLS, omit the `--cert`
and `--key` arguments.

Example `.env` file:

```
SANE_ARGS=--device="fujitsu:ScanSnap iX500:1377846" --resolution=300
LP_ARGS=-d HL-L3210CW-2
```
