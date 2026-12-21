# Set up Evan’s portable T3 workspace

Start Claude Code from this checkout and paste this instruction.

> Set up Evan’s portable T3 design and development workflow on this Mac using INSTALL.md. Check the prerequisites and run the dry run first, then install and verify the base pack, including the gstack design skills. Preserve any existing user configuration. Report collisions and tell me which sign-ins or optional tools still need my action. Leave Atlassian access pending until I have approval and can complete browser sign-in myself. Use the accounts and software already approved on this Mac.

Read [INSTALL.md](INSTALL.md) before running the installer. It covers prerequisites, optional Jev and T3 Code setup, the gstack build, and Atlassian access for Jira and Confluence. Run these commands from this checkout.

```sh
	./scripts/secret-scan.sh
	./install.sh --dry-run
	./install.sh
	./scripts/verify.sh
```

The prompt authorizes the base setup. Ask the operator to complete sign-ins through their providers. Keep credentials in the native sign-in flow or local credential store. Leave optional installations and provider registration for a separate request. For a rehearsal, pass `--home` with a throwaway directory to both the installer and verifier.
