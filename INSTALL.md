# Sina3sd Profile — installation

## Quick setup

1. Unzip the package.
2. Open your public profile repository: https://github.com/Sina3sd/Sina3sd
3. Replace its README.md with this package's README.md.
4. Upload the entire assets folder to the same repository (the README expects it next to the file).
5. Commit and open your GitHub profile. Try both GitHub appearance modes.

The PNG banners are local, so the main README does not rely on an external badge or image service. The SVG files are editable sources, included for customization. LinkedIn, Telegram, YouTube, and repository navigation are ordinary links.

## Optional automatic GitHub cards

1. Move extras/update-profile.yml to .github/workflows/update-profile.yml in your profile repository.
2. In GitHub's Actions tab, select Update profile cards and run the workflow manually once.
3. Confirm assets/github-stats.svg and assets/top-langs.svg were committed successfully.
4. Remove only the HTML comment delimiters around the optional GitHub activity section in README.md, along with its instructional lines.
5. The workflow refreshes cards each Monday; it uses the standard repository GITHUB_TOKEN and requests repository contents write permission.

If your organization or repository prohibits this permission, the commit step may fail. An inactive public repository can have scheduled workflows disabled by GitHub; if so, run or enable the workflow again. The generated images are local and remain available even if a future refresh fails. The workflow uses a maintained third-party action; review the action and each version before enabling it. Public language stats describe code composition, not skill level. No private contribution token is included.

Sources:
- https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/quickstart-for-writing-on-github
- https://github.com/stats-organization/github-readme-stats-action

## Customize

The stack reflects the previous profile and the newly confirmed QA Team Lead role, Portainer, Traefik, Harbor, Django REST APIs, and working knowledge of TypeScript. Update it with technologies you have actually used. Add real highlighted projects in the commented template. The social URLs retain the values from the previous README. No changes were made to your GitHub repository by this package.
