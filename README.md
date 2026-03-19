# HWTTP

Hand-Written Text Transport Protocol. It's a server where when someone
visits your website, the HTTP request is printed out on an office
printer, you write in your preferred headers and response body, put it
in the scanner, and it gets sent back to the client browser. What
could go wrong!

## Notes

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

I'm not sure this project was ever finished, though, so the whole
pipeline does not necessarily work. Especially the response half.
