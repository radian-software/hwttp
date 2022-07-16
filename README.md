# HWTTP

Run:

```bash
FLASK_ENV=development poetry run flask run -p 8080 --cert fullchain.pem --key privkey.pem
```

Obtain certificates (optional) with Certbot and edit `/etc/hosts` to
point your domain at localhost. If not using TLS, omit the `--cert`
and `--key` arguments.
