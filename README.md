# Previewing pull requests using GitHub Actions and ContainedIn

This repository contains the three snippets from [How to preview pull requests using GitHub Actions and ContainedIn](https://containedin.com/blog/build-pull-requests-in-sandboxes). We've included a small application so there's something to build and test.

* [`ci/preview.py`](ci/preview.py) creates a medium sandbox called `pr-<number>` with `idle_pause="http"` and copies in the contents of the pull request. It executes `npm ci`, `npm run build` and `npm test` before starting the application and printing the public link. The sandbox goes to sleep 5 minutes after the last request and wakes up when you visit the link. It's kept for 7 days after it was last used.
* [`ci/delete-preview.sh`](ci/delete-preview.sh) uses the ContainedIn API to find the previous preview by name and delete it.
* [`.github/workflows/preview.yml`](.github/workflows/preview.yml) deletes any previous preview and builds a new one when you open, update or reopen a pull request. It posts the link as a comment and updates the same comment each time you push a change. When you close the pull request it deletes the preview and changes the comment to `Preview removed: the pull request was closed`.
* [`package.json`](package.json) and [`package-lock.json`](package-lock.json) are for the example application. The build generates a single HTML page which the application serves on port 3000.

## Use it in your own repository

1. Copy `ci/` and `.github/workflows/preview.yml` into your repository.
2. Replace the line in `ci/preview.py` which builds and tests the application with your own commands.
3. Make sure your application listens on `0.0.0.0` on port 3000.
4. [Create a ContainedIn API key](https://containedin.com/account#keys) and add it as a repository secret called `CONTAINEDIN_API_KEY`.

GitHub doesn't make repository secrets available to pull requests from forks so previews are only created for branches within your own repository.