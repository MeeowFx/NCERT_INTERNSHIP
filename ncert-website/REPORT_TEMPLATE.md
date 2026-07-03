# Practical Assignment #01 — Submission Report

**Name:** Muhammad Ahmad
**Course:** AI and Software Development
**Organization:** National Cyber Emergency Response Team (NCERT)
**Date:** 3rd July, 2026

---

## 1. Ubuntu Installation

- Ubuntu version installed: `[e.g. Ubuntu 24.04.x LTS]`
- Virtualization platform used: `physical machine`
- Confirm the OS was fully updated (`sudo apt update && sudo apt upgrade`): `[Yes]`

## 2. Nginx Installation

- Nginx version installed: `[output of nginx -v]`
- Method used to install: `[e.g. sudo apt install nginx]`
- Confirmed running via: `[systemctl status nginx]`

## 3. Website Deployment

- Deployed to: `http://localhost:8080`
- Config file used: `nginx-ncert.conf` → linked into `/etc/nginx/sites-enabled/`

## 4. What I Learned

* **Operating System Administration**: Acquired practical experience installing and configuring a stable Ubuntu Linux distribution on a host system.
* **Boot Management**: Learned how to update and fix configuration issues within the GRUB bootloader to ensure smooth system startup.
* **Web Server Infrastructure**: Tried the core process of installing, enabling, and managing the runtime lifecycle of the Nginx web server using `systemctl` daemons.
* **Server Block Configuration**: Understood how Nginx handles port binding and virtual hosting by modifying deployment configuration files to listen on custom ports like `8080`.
* **Linux Directory Structure**: Learned the critical architectural difference between a user's isolated home directory (`/home/user`) and public system deployment directories (`/var/www`).
* **System Permission Controls**: Checked the functional understanding of ownership rights (`chown`) and learned how root access restrictions impact file modification within a graphical user interface (GUI).

## 5. Challenges Faced

* **Browser Connection Refusal**: The web browser failed to connect to `http://localhost:8080` right after the initial deployment phase, returning an active site error page.
* **Port Configuration Conflicts**: The default out-of-the-box Nginx configuration file automatically bound the server to port `80`, bypassing the project's target port requirements.
* **GUI File System Isolation**: The Linux directory tree structure isolated `/var/www` outside the user's home directory branch, rendering the website folder invisible in standard file manager shortcuts.
* **Root File Permissions Lock**: The graphical file manager displayed a lock icon on the website's `index.html` file and blocked manual text editing because the folder was created under administrative `root` ownership.

## 6. How I Resolved Them
With the help from my fellow-mates and Artifical Intellegence I was able to:
* **Purged Default Site Configurations**: Removed the default active symbolic link located at `/etc/nginx/sites-enabled/default` to immediately terminate port 80 routing overrides.
* **Explicit Server Block Definition**: Authored a dedicated deployment file inside `/etc/nginx/sites-available/` that explicitly declared the `listen 8080;` and `server_name localhost;` rules.
* **Enabled Configuration Symlinks**: Executed the `ln -s` command to register the new configuration to the live `sites-enabled` path and verified configuration integrity using the `sudo nginx -t` diagnostic tool before restarting the service.
* **Targeted Directory Launch via Terminal**: Bypassed hidden file manager sidebar limits by triggering the system's graphical file browser directly from the terminal via the `nautilus /var/www/mywebsite` command.
* **Recursive Ownership Modification**: Executed the `sudo chown -R meowfx:meowfx /var/www/mywebsite` command to dynamically transfer folder ownership to the local user profile, stripping away the graphical filesystem write locks.
