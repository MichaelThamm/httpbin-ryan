Hello onboarder!

This repository is a copy of the original [httpbin](https://github.com/psf/httpbin) with some minimal changes to make it ready for charming.

Your task is to package and deploy the httpbin application on Kubernetes using [Rockcraft](https://documentation.ubuntu.com/rockcraft/) and [Charmcraft](https://documentation.ubuntu.com/charmcraft/), following a similar approach to the [Flask Kubernetes charm tutorial](https://documentation.ubuntu.com/charmcraft/stable/tutorial/kubernetes-charm-flask/).

The CI workflow **"Test onboarding task"** (`.github/workflows/charm-test.yml`) is currently failing. You will have achieved your goal when the CI workflow **"Test onboarding task"** passes on your repository.

# Preparation

## Set up your repository

Use this repository **as a template** (don't fork it!):

<img width="1504" height="370" alt="Screenshot from 2026-03-03 11-50-25" src="https://github.com/user-attachments/assets/6fc55dc1-a702-41fc-80de-9d740cdbd237" />

Create a **private** repository under your own GitHub account (not Canonical):

<img width="1035" height="677" alt="Screenshot from 2026-03-03 11-50-50" src="https://github.com/user-attachments/assets/94836be2-6271-4a45-ad2e-0be4ed65a39d" />

## Signed Commits

Before starting, please ensure that your git client is configured to sign commits with a key registered on your Canonical GitHub account.

1. [Generate SSH key](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent#generating-a-new-ssh-key)
2. Add the public key to the GitHub account you are using to work with Canonical (Settings > SSH and GPG keys > New SSH Key > Key type = **Signing Key**).
3. `git config --global gpg.format ssh`
4. `git config --global user.signingkey ~/.ssh/<name_of_generated_public_key>`
5. `git config --global commit.gpgsign true`

> **Note:** If you skip this step and introduce unsigned commits to your branch, you will need to follow the steps above and then squash all commits into a single signed commit (or learn how to rewrite history — that's good practice too!).

# Your task

Familiarity with Flask is recommended. Read through the original httpbin documentation below to understand the application before you start.

You need to:

1. **Create a rock** — write a `rockcraft.yaml` at the root of the repository using the `flask-framework` extension to package the httpbin app into an OCI image.

2. **Create a charm** — write a `charm/charmcraft.yaml` using the `flask-framework` extension to produce a Juju charm that deploys the app on Kubernetes.

3. **Add a config option to set [MAX_CONTEXT_LENGTH](https://flask.palletsprojects.com/en/stable/patterns/fileuploads/#improving-uploads)** — the charm must declare a configuration option named `max-context-length`, so the user can restrict the maximum length of the payload. See [Add a new configuration](https://documentation.ubuntu.com/charmcraft/stable/howto/manage-web-app-charms/configure-web-app-charm/#add-a-new-configuration).

The CI workflow (`.github/workflows/charm-test.yml`) is the ground truth — read it carefully. It will build your rock, build your charm, deploy them with Juju, and verify the application is serving live traffic (and limiting the payload length with the configuration option).

This task requires no modifications to the httpbin application.

# Success conditions

Consider your task done when:

- The CI workflow **"Test onboarding task"** passes on your private repository. The CI workflow file should not be modified.

# Delivery

Grant your onboarding mentors (details in your Jira ticket) access to your private repository so they can review your work.

# Tips

- Run `charmcraft expand-extensions` from inside the `charm/` directory to see the full generated charm configuration — very useful to understand what the `flask-framework` extension provides out of the box.
- The integration test has [tmate](https://github.com/mxschmitt/action-tmate) enabled, so you can easily ssh and debug the action.

---

You can find the original `README.md` in [`UPSTREAM_README.md`](UPSTREAM_README.md)
