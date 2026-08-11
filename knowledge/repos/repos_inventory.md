# Veloserve Repository Inventory

Generated: Tue Aug 11 10:04:00 CEST 2026

## community

**Remote:** https://github.com/veloserve/community.git

**Default branch:** unknown

**Recent commits:**

**Detected files:**

**Top-level structure:**
.git

## licensing

**Remote:** https://github.com/veloserve/licensing.git

**Default branch:** unknown

**Recent commits:**

**Detected files:**

**Top-level structure:**
.git

## platform

**Remote:** https://github.com/veloserve/platform.git

**Default branch:** main

**Recent commits:**
1f03017 fix: harden billing webhook replay handling
1c56cfd Merge pull request #48 from veloserve/fix/checkout-complete-idempotency
f336a90 fix: harden checkout completion replay
eb94fe5 Merge pull request #46 from veloserve/fix/magic-link-auth-concurrency-tests
3cc5924 test: cover repeated magic-link verification

**Detected files:**
./Cargo.toml
./Dockerfile
./README.md

**Top-level structure:**
.dockerignore
.foo
.git
.github
.gitignore
CONTRIBUTING.md
Cargo.lock
Cargo.toml
Dockerfile
README.md
apps
crates
deploy
docs
fly.toml
github-test.txt
scripts
target

## velopanel

**Remote:** https://github.com/veloserve/velopanel.git

**Default branch:** main

**Recent commits:**
2544b6e fix: tighten domain and database validation
d1c1edc Merge pull request #31 from veloserve/fix/account-limit-serialization
99914f6 fix: serialize account limit mutations
c22bb96 Merge pull request #29 from veloserve/fix/account-ownership-hardening
c4a39b7 style: apply rustfmt import layout

**Detected files:**
./Cargo.toml
./README.md
./panel-ui/package.json

**Top-level structure:**
.git
.github
.gitignore
CHANGELOG.md
Cargo.lock
Cargo.toml
README.md
deploy-to-lima.sh
install.sh
migrations
panel-ui
src
target
uninstall.sh
velopanel.example.toml
velopanel.service

## veloserve

**Remote:** https://github.com/veloserve/veloserve.git

**Default branch:** main

**Recent commits:**
37ffd63 Merge pull request #35 from veloserve/fix/pricing-page
7dc3acc feat: rewrite pricing around domains + VeloPanel, add VeloPanel section to homepage
4753fb1 Merge pull request #34 from veloserve/fix/pricing-page
4375de3 fix: use root vercel.json for pricing rewrite, remove duplicate
f30d83f Merge pull request #33 from veloserve/fix/pricing-page

**Detected files:**
./Cargo.toml
./README.md
./cpanel/README.md
./docs-site/requirements.txt
./docs/README.md
./wordpress-plugin/README.md

**Top-level structure:**
.devcontainer
.git
.github
.gitignore
.gitpod.Dockerfile
.gitpod.yml
CHANGELOG.md
CONTRIBUTING.md
Cargo.toml
Makefile
README.md
build.rs
cpanel
docs
docs-site
examples
scripts
src
tests
veloserve.toml
vercel.json
website
wordpress-plugin
wordpress-sapi.toml
wordpress.toml

