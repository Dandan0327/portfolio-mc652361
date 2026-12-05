# How to publish this portfolio to GitHub

## 1. Create a public repository on GitHub

1. Sign in to GitHub and create a **new public** repository.
   - Recommended name: `portfolio-mc652361` (or your username.github.io if you want a personal site).
   - Do **not** initialize it with a README, .gitignore or license (this folder already has them).

## 2. Push this local folder

Open PowerShell in this folder and run:

```powershell
git init
git add .
git commit -m "CISC7204 data science portfolio"
git branch -M main
git remote add origin https://github.com/<your-github-username>/<repository-name>.git
git push -u origin main
```

Replace `<your-github-username>` and `<repository-name>` with the values from step 1.

## 3. Fill in your links

Open `README.md` and replace:

- `https://github.com/<your-github-username>` with your real GitHub profile link
- `<your-email@um.edu.mo>` with your real email

Commit and push again:

```powershell
git add .
git commit -m "Add profile links"
git push
```

## 4. Post to the Moodle Portfolio forum

1. Open the Personal Registration forum:
   https://ummoodle.um.edu.mo/mod/forum/view.php?id=1286525
2. Start a thread titled **My Data Science Portfolio Details**.
3. Put your repository link in the post body.
4. Make sure the thread is posted under **your own name** group, not under a pair or team name.

## 5. Remaining individual deliverables (due 2026-12-05 23:00)

- Upload the 10–15 minute individual storytelling video (mp4):
  https://ummoodle.um.edu.mo/mod/assign/view.php?id=1301774
- Post your individual storytelling PPT, long-video link and short individual demo video link
  under your own name group in the collaborative forum:
  https://ummoodle.um.edu.mo/mod/forum/view.php?id=1265498
- Team deliverables (archive, report, PPT) are already submitted by the team.
