# Self-hosted Mastodon sharing component

This bundle contains `@justinribeiro/share-to-mastodon` 2.0.2 and its Lit
dependencies. It replaces the theme's dynamically generated jsDelivr module.
The component source is https://github.com/justinribeiro/share-to-mastodon.
Dependency versions are recorded in `dependency-lock.json`; license notices
are included alongside the bundle and in the generated JavaScript.

To reproduce the bundle, copy `package.json` and `dependency-lock.json` into
a temporary directory, naming the latter `package-lock.json`. In that directory:

```sh
npm ci --ignore-scripts
node_modules/.bin/esbuild node_modules/@justinribeiro/share-to-mastodon/share-to-mastodon.js --bundle --minify --format=esm --legal-comments=eof --outfile=share-to-mastodon-2.0.2.min.js
```

Copy the generated JavaScript back here. No npm build step is needed for the
normal Jekyll deployment. The include override is `_includes/post-sharing.html`.
