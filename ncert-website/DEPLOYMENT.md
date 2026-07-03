# Deploying the NCERT Website — Ubuntu + Nginx (port 8080)

These steps cover Tasks 1–3 of the assignment: Ubuntu setup, Nginx installation,
and deploying this site so it's reachable at `http://localhost:8080`.

## 1. Ubuntu — confirm the OS is up to date

```bash
lsb_release -a          # confirm Ubuntu version (should be the latest LTS/stable)
sudo apt update
sudo apt upgrade -y
```

Take a screenshot of the desktop and of `lsb_release -a` output for submission.

## 2. Install Nginx

```bash
sudo apt install nginx -y
nginx -v                 # verify installed version — screenshot this
sudo systemctl status nginx   # confirm it's running (active)
```

If Nginx isn't running:

```bash
sudo systemctl start nginx
sudo systemctl enable nginx
```

## 3. Copy the website onto the server

```bash
sudo mkdir -p /var/www/ncert-website
sudo cp -r index.html css js /var/www/ncert-website/
sudo chown -R www-data:www-data /var/www/ncert-website
```

## 4. Add the site config and expose it on port 8080

```bash
sudo cp nginx-ncert.conf /etc/nginx/sites-available/ncert
sudo ln -s /etc/nginx/sites-available/ncert /etc/nginx/sites-enabled/

# optional: disable the default site if it also listens on 80/8080
sudo rm -f /etc/nginx/sites-enabled/default

sudo nginx -t             # test the config for syntax errors
sudo systemctl reload nginx
```

## 5. Verify

Open a browser (inside the VM, or via port-forwarding if using VirtualBox/VMware) to:

```
http://localhost:8080
```

Screenshot the loaded homepage for submission — this satisfies Task 3 and the
"Website running successfully on http://localhost:8080" requirement.

## Notes on ports in a VM

- **VirtualBox (NAT)**: add a port-forwarding rule, Host port `8080` → Guest port `8080`,
  then browse to `http://localhost:8080` from the host machine.
- **VMware / Bridged networking**: the guest already has its own IP on the LAN;
  browsing `http://localhost:8080` from *inside* the guest works directly.
- **Physical machine**: no extra step needed.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `nginx -t` fails | typo in `nginx-ncert.conf` or a duplicate `listen 8080` elsewhere | check `/etc/nginx/sites-enabled/` for conflicts |
| Port 8080 refused | Nginx not reloaded, or another process on 8080 | `sudo ss -tulpn \| grep 8080`, then `sudo systemctl reload nginx` |
| Blank/404 page | wrong `root` path in the server block | confirm `/var/www/ncert-website/index.html` exists |
| Fonts don't load | no internet access on the VM | fonts are loaded from Google Fonts CDN; site still works without them (falls back to system fonts) |
