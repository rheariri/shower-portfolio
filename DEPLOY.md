# Putting this online for free (VS Code + websites only, no terminal)

You'll end up with a link like `https://shower-debate.vercel.app`. It takes about 15 minutes.
You need **VS Code**, a free **GitHub** account, and the **Azure** account that owns the
`shower-debate-resource` AI resource.

## 1. Get a fresh Azure key (important)

The old key was written inside `server.py` and has been shared in a zip file, so treat it as
public and replace it:

1. Go to https://portal.azure.com and sign in.
2. Search for **shower-debate-resource** and open it.
3. In the left menu open **Resource Management → Keys and Endpoint**.
4. Click **Regenerate Key 1**, confirm, then click the copy icon next to **KEY 1**.
   Keep it somewhere private for steps 2 and 4. (The old key stops working.)

While you're in Azure, it's worth adding a spending limit alert:
search **Cost Management → Budgets → Add**, set a small monthly amount (e.g. $5) and your email.

## 2. (Optional) Run it on your own computer

1. In VS Code, open this folder (**File → Open Folder…**).
2. Right-click `.env.example` → **Copy**, then right-click in the file list → **Paste**,
   and rename the copy to exactly `.env`.
3. Open `.env` and replace `paste-your-key-here` with your key. Save.
4. Run `server.py` with VS Code's **Run Python File** button (top-right ▷), then open
   http://localhost:8000/shower.html. (Needs the Python extension and, the first time,
   the packages in `requirements.txt`.)

`.env` is listed in `.gitignore`, so it will never be uploaded to GitHub.

## 3. Publish the folder to GitHub

1. In VS Code, click the **Source Control** icon in the left sidebar.
2. Click **Publish to GitHub**, sign in if asked, and pick public or private (either works).
3. Before confirming, check that **`.env` is not in the list** of files being published
   (it shouldn't be). Keep everything else checked and confirm.

## 4. Deploy on Vercel

1. Go to https://vercel.com and choose **Sign Up → Continue with GitHub** (the free Hobby plan).
2. Click **Add New… → Project**, find your repository and click **Import**.
3. Leave **Framework Preset** as **Other** and leave the build settings empty.
4. Open **Environment Variables** and add:
   - **Key:** `AZURE_OPENAI_API_KEY`
   - **Value:** the key from step 1
5. Click **Deploy**. After about a minute you'll get your link.

Open it, pick a side and type an argument. The very first argument after a long idle period
can take up to ~30 seconds while Azure wakes the model up; after that it's quick.

## Making changes later

Edit in VS Code → **Source Control** → type a message → **Commit** → **Sync Changes**.
Vercel redeploys automatically within a minute.

## If something goes wrong

- **Arguments never get scored:** in Vercel open the project → **Logs**. If it says
  `AZURE_OPENAI_API_KEY is not set`, re-check step 4.4, then **Deployments → ⋯ → Redeploy**.
- **"model error … 401":** the key is wrong or was regenerated again; update it in
  Vercel → **Settings → Environment Variables**, then redeploy.
- **Handwritten title looks like a normal font:** hard-refresh the page (Ctrl+Shift+R).
