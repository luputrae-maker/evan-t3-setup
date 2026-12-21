# Build the bundled gstack tools

The base install includes gstack 1.99.0.0 source and skill instructions. It works offline and leaves your existing tool configuration under the portable installer's control. Use text-based design consultation and review without building the local tools. Build them when you need the browser, design, or document command.

## Where the files go

The portable installer's canonical checkout is `~/.agents/skills/gstack`. Each client gets a `gstack` entry pointing to that checkout. Claude gets unprefixed entries such as `design-review` and `office-hours`. Codex, OpenCode, and Cursor get their namespaced entries, such as `gstack-design-review`, with their own rendered instructions where available. The skill manifest lists the paths per client.

The Studio uses individual skill directories in Claude and Cursor. The Claude directories link their instructions and references into gstack. Codex and OpenCode link their skill directories to separate host renders. The portable setup links whole entries to the matching source and render under the selected home.

The snapshot comes from [gstack](https://github.com/garrytan/gstack) at revision `f0cd9f8c4b453c1eadd714e4149174ee01179eae`. The MIT license and third-party notices are in the installed checkout. The pack includes extension icons and documentation PNGs as source assets. It omits npm packages, the upstream developer test corpus, Git and host state, and rebuildable outputs. The manifest lists the exclusions and the source files adapted for portability.

Upgrade this bundled snapshot by applying a newer portable pack. Use the upstream gstack upgrade workflow for separate upstream installations.

## Compile the local tools

Use these commands only if the Mac allows Bun, package downloads, and locally built executables. Check for the Bun version first.

```sh
if command -v bun >/dev/null 2>&1; then
  bun --version
else
  printf '%s\n' 'Bun is unavailable. The base gstack skill install is complete.'
fi
```

The shipped source requires Bun 1.4.2 or newer. If Bun is unavailable or blocked, the base install is complete. Leave the optional tools unbuilt and ask IT for its approved installation method when you need them. [Bun installation](https://bun.com/docs/installation)

Run the following in the installed source directory. These commands use the pinned lockfile and compile the executables directly. They skip dependency lifecycle scripts and keep Bun's cache under the selected home. The portable installer already installs the host entries, so use these commands in place of the upstream `./setup` installer. [Bun install options](https://bun.com/docs/pm/cli/install)

```sh
cd "$HOME/.agents/skills/gstack"
export BUN_INSTALL_CACHE_DIR="$HOME/.cache/portable-gstack/bun"
bun install --frozen-lockfile --ignore-scripts

mkdir -p browse/dist design/dist make-pdf/dist
bun build --compile --no-compile-autoload-dotenv --no-compile-autoload-bunfig browse/src/cli.ts --outfile browse/dist/browse
bun build --compile --no-compile-autoload-dotenv --no-compile-autoload-bunfig browse/src/find-browse.ts --outfile browse/dist/find-browse
bun build --compile --no-compile-autoload-dotenv --no-compile-autoload-bunfig design/src/cli.ts --outfile design/dist/design
bun build --compile --no-compile-autoload-dotenv --no-compile-autoload-bunfig make-pdf/src/cli.ts --outfile make-pdf/dist/pdf
bun build --compile --no-compile-autoload-dotenv --no-compile-autoload-bunfig bin/gstack-global-discover.ts --outfile bin/gstack-global-discover

printf '%s\n' f0cd9f8c4b453c1eadd714e4149174ee01179eae | tee browse/dist/.version design/dist/.version make-pdf/dist/.version >/dev/null
bun run vendor:xterm

(
  cd lib/diagram-render
  bun install --frozen-lockfile --ignore-scripts
  mkdir -p dist
  bun run scripts/build.ts
)
```

The optional CSO runner also needs a C compiler. To build it, run `bun run build:cso` from the same directory. This writes to gstack's own `bin` directory.

If the Mac allows a Chromium download for browser and PDF rendering, run `bun x playwright install chromium` from the same directory. Browser or design services may require their own organization-approved sign-in when you use them.

Keep the original packed source files in place so install verification and restore can compare them. Optional build output, installed dependencies, and caches remain local to the target home. Remove those generated files separately if you later want to reclaim the space.
