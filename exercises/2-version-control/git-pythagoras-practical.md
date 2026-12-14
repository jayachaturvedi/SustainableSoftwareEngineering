# Git and GitHub Practical: Pythagoras Calculator

## Introduction

In this practical, you will develop a small Python program that calculates the hypotenuse of a right-angled triangle using Pythagoras' theorem.

You will use Git to track changes to your code and GitHub to store your project online.

You will also explore how version control supports collaboration between researchers and developers.

By the end of the practical, you should be able to:

- Create a local Git repository.
- Track and commit changes to files.
- Understand the difference between committing and pushing.
- Use branches to develop new features.
- Push a branch to GitHub.
- Create and merge a pull request on GitHub.
- Use the VS Code Git tools to inspect your commit history.
- Collaborate with another contributor using GitHub.
- Understand why documentation is important for sustainable research software.

---

## 1. Setting up your development environment

You can complete this practical using either your own computer or GitHub Codespaces.

### Option A: Use GitHub Codespaces

GitHub Codespaces provides a cloud-based development environment. It allows you to edit and run code in your browser without installing Python, Git or Visual Studio Code locally.

1. Sign in to [GitHub](https://github.com/).
2. Create a new repository called `pythagoras-calculator`.
3. Give the repository a short description, such as `A simple Python calculator for Pythagoras' theorem`.
4. Choose whether the repository should be public or private.
5. Select **Create repository**.
6. Select the green **Code** button.
7. Open the **Codespaces** tab.
8. Select **Create codespace on main**.

Wait for the Codespace to start. You should see a development environment similar to Visual Studio Code.

### Option B: Install the software locally

If you prefer to work on your own computer, install the following:

- **Python:** Download it from [python.org](https://www.python.org/downloads/).
- **Git:** Download it from [git-scm.com](https://git-scm.com/downloads).
- **Visual Studio Code:** Download it from [code.visualstudio.com](https://code.visualstudio.com/).

During installation, make sure Git and Python are available from your command line.

Open a terminal and check that they are installed:

```bash
python --version
git --version
```

On some systems, you may need to use `python3` instead of `python`.

### Configure Git

Git needs to know who is making commits. Enter your name and email address:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

I would recommend using the name and email address associated with your GitHub account.

You can check your configuration with:

```bash
git config --global --list
```

---

## 2. Create your Pythagoras project

Create a new file called:

`pythagoras.py`

Add the following code (this is the initial code we used in coding practices):

```python
import math

var1 = int(input("Enter first number: "))
var2 = int(input("Enter second number: "))

var3 = var1 ** 2
var4 = var2 ** 2

var5 = var3 + var4

var6 = math.sqrt(var5)

print(var6)
```

This program asks the user for two numbers and calculates the length of the hypotenuse.

Run the program:

```bash
python pythagoras.py
```

Try entering `3` and `4`. The result should be `5.0`.

You will improve the program as you work through the practical.

---

## 3. Create a README file

Good software should include documentation explaining what it does and how to use it.

In a research project, documentation is particularly important because other researchers may need to understand, reuse, modify or reproduce your work several years after it was originally written.

Create a new file called:

`README.md`

Add some content that explains what is contained in this repository. You can explain the files it contains, any folders, and any other information that is essential for someone to understand your repository.

You can also add things like your contact details, or link to a paper that uses this code, etc.

I have provided an example with the following content, but you can create your own content:

````markdown
# Pythagoras Calculator

A simple Python program that calculates the hypotenuse of a right-angled triangle using Pythagoras' theorem.

## Requirements

- Python 3

## How to use

1. Download or clone this repository.
2. Open a terminal in the project directory.
3. Run the program:

   ```bash
   python pythagoras.py
   ```

4. Enter the lengths of the two shorter sides of the triangle when prompted.

## Example

For a triangle with sides of length 3 and 4, the program calculates a hypotenuse of 5.

## Purpose

This project is used as a teaching example to demonstrate software development practices, version control and collaboration.
````

Save the file.

### Why is a README important?

A README should help someone understand:

- What the software does.
- What the software is intended to be used for.
- What they need to install before using it.
- How to run the software.
- How to use its main features.
- Where to find further information.

For research software, documentation can also explain how to reproduce an analysis, identify data requirements and describe known limitations.

**A program that works but cannot be understood or used by others is less sustainable.**

---

## 4. Initialise a Git repository

Git is a version control system. It records changes to files over time, allowing you to inspect previous versions and collaborate with other developers.

Open a terminal in your project directory.

Initialise a Git repository:

```bash
git init
```

Git will create a hidden `.git` directory containing the repository's version history and configuration.

Check the repository status:

```bash
git status
```

You should see that `pythagoras.py` and `README.md` are currently untracked.

### Add files to Git

Before Git can include files in a commit, you need to stage them:

```bash
git add pythagoras.py README.md
```

Check the status again:

```bash
git status
```

The files should now appear as staged changes.

### Make your first commit

A commit is a snapshot of the changes you have staged.

Create your first commit:

```bash
git commit -m "Initial Pythagoras calculator"
```

You have now created your first version-controlled snapshot.

Check the commit history:

```bash
git log --oneline
```

You should see your new commit and its unique identifier.

### What is a commit?

A commit records:

- The changes included in that snapshot.
- Who made the commit.
- When it was made.
- A unique identifier.
- A message describing the changes.

A useful commit message explains what has changed.

For example:

- `Initial Pythagoras calculator`
- `Improve variable names and comments`
- `Add input validation`

It is best to avoid vague messages such as `changes`, `update` or `stuff`. Sometimes we are doing things in a rush, and might be tempted to use such vague messages. But, it will be worth the effort to make the time to do this properly right from the start.

---

## 5. Explore Git in Visual Studio Code (if applicable)

Git can be used from the command line, but Visual Studio Code also provides a graphical interface.

This can help you understand what Git is doing.

### Open the Git panel

In Visual Studio Code:

- Press **Ctrl + Shift + G** on Windows or Linux.
- Press **Cmd + Shift + G** on macOS.

This opens the **Source Control** panel on the left-hand side.

The panel shows:

- Changed files.
- Staged changes.
- A place to enter commit messages.
- Options to commit and synchronise changes.

You can also stage files and commit changes using the graphical interface instead of the terminal.

### View the Git history graph

The Git graph provides a visual representation of your repository history.

Depending on your version of Visual Studio Code, you may be able to open the graph from the Source Control panel or the Timeline/Graph views.

If you cannot find a commit graph, you can install the **Git Graph** extension:

1. Open the Extensions panel.
2. Search for `Git Graph`.
3. Install the extension.
4. Open the Git Graph view.

The graph allows you to see:

- Individual commits.
- The order in which commits were made.
- Different branches.
- Where branches split.
- Where branches are merged.

This is particularly useful when working with multiple contributors.

---

## 6. Connect your repository to GitHub

Git stores your version history locally. GitHub provides an online location where you can store and share your repository.

You will now connect your local repository to the GitHub repository you created earlier.

### Create a GitHub personal access token (Not required if you are using codespaces)

When using HTTPS to push changes from your local Git repository, GitHub may require a personal access token rather than your account password.

A personal access token acts as a credential for Git operations.

To create one:

1. Sign in to GitHub.
2. Select your profile picture in the top-right corner.
3. Select **Settings**.
4. Scroll down to **Developer settings**.
5. Select **Personal access tokens**.
6. Select **Tokens (classic)**.
7. Select **Generate new token**, then **Generate new token (classic)**.
8. Give the token a descriptive note, such as `Git practical`.
9. Choose an expiry date.
10. Under **Select scopes**, tick the `repo` scope.
11. Generate the token.
12. Copy the token and store it somewhere secure.

<aside>
**Important:** The `repo` scope gives the token access to repositories, including private repositories. Only grant the permissions you need. Never share your token, upload it to GitHub or include it in your source code.
</aside>

GitHub may only show you the token once. If you lose it, you will need to generate another one.

When Git asks for your credentials during a push:

- Enter your GitHub username as the username.
- Paste your personal access token as the password.

You can also use GitHub's newer fine-grained personal access tokens. For this practical, give the token access only to the repository you need and grant the necessary repository permissions, including **Contents: Read and write**.

For more information, see the [GitHub documentation on personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens).

### Connect your local repository

On your GitHub repository page, select the green **Code** button and copy the HTTPS URL.

It will look something like:

`https://github.com/USERNAME/pythagoras-calculator.git`

In your terminal, add this as the remote repository:

```bash
git remote add origin https://github.com/USERNAME/pythagoras-calculator.git
```

Replace the URL with the address of your own repository.

If this says "Error: remote origin already exists", move on to the next step to check that it is already there.

Check that the remote has been added:

```bash
git remote -v
```

### Push your first commit

Make sure your main branch is called `main`:

```bash
git branch -M main
```

Push your local repository to GitHub:

```bash
git push -u origin main
```

If Git asks for your credentials, use your GitHub username and personal access token.

Refresh your GitHub repository page. You should now see your Python file and README.

### Commit versus push

These two operations do different things:

- **Commit:** Saves a snapshot of your changes in your local Git repository.
- **Push:** Sends your local commits to a remote repository, such as GitHub.

You can make several commits locally before pushing them to GitHub.

---

## 7. Improve the code

Now you will improve the readability of the Pythagoras program.

I have provided an example by improving the original contents of `pythagoras.py` with:

```python
import math

# Ask the user to enter the lengths of the two shorter sides
side_a = float(input("Enter the length of the first side: "))
side_b = float(input("Enter the length of the second side: "))

# Calculate the square of each side
side_a_squared = side_a ** 2
side_b_squared = side_b ** 2

# Add the squared values together
sum_of_squares = side_a_squared + side_b_squared

# Calculate the square root to find the hypotenuse
hypotenuse = math.sqrt(sum_of_squares)

# Display the result
print("The length of the hypotenuse is:", hypotenuse)
```

Notice the improvements:

- Variable names describe what the values represent.
- Comments explain the purpose of different sections.
- The program uses `float()` so that decimal side lengths can be entered.
- The code is easier to understand and maintain.

Save the file.

### Commit your improvements

Check which files have changed:

```bash
git status
```

Review the changes:

```bash
git diff
```

Stage and commit the improved code:

```bash
git add pythagoras.py
git commit -m "Improve code readability"
```

Push your changes to GitHub:

```bash
git push
```

You should now have two commits in your Git history.

---

## 8. Create a branch for a new feature

Branches allow you to develop new features without changing the main version of your software.

For example, imagine that you want to add a calculation for the area of the right-angled triangle.

Rather than changing `main` directly, you can create a separate branch.

Create and switch to a new branch:

```bash
git switch -c add-triangle-area
```

Check which branch you are using:

```bash
git branch
```

The current branch is marked with an asterisk.

### Add the new feature

Open `pythagoras.py` and add the following calculation after the hypotenuse calculation:

```python
# Calculate the area of the right-angled triangle
area = (side_a * side_b) / 2
```

Add the following line after the existing print statement:

```python
print("The area of the triangle is:", area)
```

Save the file and run the program:

```bash
python pythagoras.py
```

Test it using side lengths of `3` and `4`.

You should see:

- Hypotenuse: `5.0`
- Triangle area: `6.0`

### Commit your feature

Stage and commit your changes:

```bash
git add pythagoras.py
git commit -m "Add triangle area calculation"
```

### Push your feature branch to GitHub

Before merging the feature into `main`, push the branch to GitHub:

```bash
git push -u origin add-triangle-area
```

Refresh GitHub and look at the branch selector. You should now be able to see your new branch.

Pushing the branch makes it available online so that you can review it, create a pull request or share it with another contributor.

---

## 9. Merge your branch using a GitHub pull request

A common way to merge changes into the main branch is to use a **pull request** on GitHub.

A pull request allows someone to review proposed changes before they are merged.

### Create a pull request

1. Open your repository on GitHub.
2. You may see a message offering to create a pull request for your recently pushed branch. Select **Compare & pull request**.
3. If you do not see this message, select the **Pull requests** tab.
4. Select **New pull request**.
5. Set the base branch to `main`.
6. Set the compare branch to `add-triangle-area`.
7. Review the changes shown.
8. Select **Create pull request**.
9. Give the pull request a descriptive title, such as `Add triangle area calculation`.
10. Add a short description explaining what the change does.
11. Select **Create pull request**.

### Review and merge the pull request

Look at the changes shown in the pull request:

- Does the new calculation look correct?
- Are the variable names understandable?
- Are comments useful?
- Has the change introduced any problems?
- Does the feature do what the contributor intended?

If the changes look correct:

1. Select **Merge pull request**.
2. Confirm the merge.

The feature branch has now been merged into `main` on GitHub.

### Pull the merged changes into your local repository

Your local `main` branch does not automatically update when you merge a pull request on GitHub.

Switch back to your local main branch:

```bash
git switch main
```

Download and integrate the latest changes:

```bash
git pull origin main
```

Your local `main` branch should now contain the triangle area calculation.

You can check the commit history:

```bash
git log --oneline --graph --all
```

The graph should show the commits and branch history.

### Why use pull requests?

Pull requests are useful because they allow:

- Code review before changes are accepted.
- Discussion between collaborators.
- Errors to be identified before merging.
- Changes to be tested.
- A record of why a change was made.

This is particularly valuable in research software projects where code may be used by several researchers and needs to be understandable and trustworthy.

---

## 10. Simulate collaboration with another researcher

In this exercise, you will simulate another researcher contributing to your project.

One person will act as the repository owner. Another person will act as a contributor.

If you are working alone, you can simulate both roles using a second GitHub account or by creating a separate clone of your repository.

### Step 1: Repository owner invites a contributor

The repository owner should:

1. Open the repository on GitHub.
2. Select **Settings**.
3. Open **Collaborators** or **Collaborators and teams**.
4. Select **Add people**.
5. Search for the contributor's GitHub username.
6. Send the invitation.

The contributor must accept the invitation.

The contributor now has permission to work in the repository.

### Step 2: Contributor clones the repository

The contributor should copy the repository's HTTPS URL from GitHub.

They should then clone it:

```bash
git clone https://github.com/USERNAME/pythagoras-calculator.git
```

Move into the project directory:

```bash
cd pythagoras-calculator
```

### Step 3: Contributor creates a new branch

The contributor should create a branch for their changes:

```bash
git switch -c add-project-information
```

This keeps their work separate from the main branch.

### Step 4: Contributor creates a new file

The contributor should create a file called:

`contribution.md`

Add the following content:

```markdown
# Contribution

This file was added by another researcher.

The Pythagoras calculator demonstrates how version control can be used to develop and share research software.

The software can be extended with additional mathematical calculations.
```

Save the file.

### Step 5: Contributor commits and pushes the changes

The contributor stages the new file:

```bash
git add contribution.md
```

They commit the change:

```bash
git commit -m "Add contribution information"
```

They push their branch to the repository:

```bash
git push -u origin add-project-information
```

The contributor's branch is now available on GitHub.

### Step 6: Contributor creates a pull request

The contributor should:

1. Open the repository on GitHub.
2. Select **Compare & pull request** if the option appears.
3. Otherwise, open the **Pull requests** tab and select **New pull request**.
4. Set the base branch to `main`.
5. Set the compare branch to `add-project-information`.
6. Review the proposed changes.
7. Add a title, such as `Add contribution information`.
8. Explain the purpose of the new file.
9. Select **Create pull request**.

The contributor has now proposed a change to the repository.

### Step 7: Repository owner reviews the contribution

The repository owner should open the pull request.

Review the new `contribution.md` file.

Consider:

- Is the information useful?
- Is the documentation clear?
- Does the file belong in the project?
- Is the proposed change appropriate?

If the contribution is acceptable, select **Merge pull request** and confirm the merge.

The new file is now part of the main branch on GitHub.

### Step 8: Repository owner updates their local copy

The repository owner should open their local project and switch to `main`:

```bash
git switch main
```

They should then pull the latest changes:

```bash
git pull origin main
```

The new `contribution.md` file should now appear in their local project.

### Step 9: Inspect the collaboration history

Use the following command:

```bash
git log --oneline --graph --all
```

You should be able to see the history of commits and branches.

You can also inspect the pull request on GitHub to see the discussion and review history.

### Additional Task

How will you revert to a previous version, if needed? 

Hint: You can view your commit history using 

```bash
git log --oneline
```
and follow this by a restore or revert command (see table below). Git doesn't delete the newer versions when you restore an older one. Your previous commits remain in the history, so you can continue to look back at them.


### Key Takeaways

This exercise demonstrates how researchers can contribute to a shared software project without directly changing the main version.

The process provides opportunities for discussion, review and quality control.

It also creates a record of who contributed changes and why those changes were accepted.

### Key points

Version control contributes to software sustainability by:

- Preserving a history of software development.
- Making it possible to identify and reverse unwanted changes.
- Supporting collaboration between researchers.
- Allowing new features to be developed separately.
- Supporting review and quality assurance.
- Making software easier to maintain and extend.

Combined with good coding practices and clear documentation, version control helps ensure that research software remains understandable, usable and valuable over time.

---

## 11. Useful Git commands

| Command | Purpose |
|---|---|
| `git init` | Create a new local repository |
| `git status` | Check the state of your working directory |
| `git add filename` | Stage a file |
| `git add .` | Stage all changes in the current directory |
| `git commit -m "message"` | Commit staged changes |
| `git log --oneline` | View a short commit history |
| `git log --oneline --graph --all` | View commits and branches as a graph |
| `git diff` | View unstaged changes |
| `git branch` | List local branches |
| `git switch branch-name` | Switch branches |
| `git switch -c branch-name` | Create and switch to a new branch |
| `git merge branch-name` | Merge a branch into the current branch |
| `git remote -v` | View remote repositories |
| `git push` | Upload local commits to a remote repository |
| `git pull` | Download and integrate remote changes |
| `git clone URL` | Copy a remote repository to your computer |
| `git show COMMIT_ID` | Inspect an older commit |
| `git checkout COMMIT_ID` | Temporarily view an older commit |
| `git restore --source=COMMIT_ID FILE` | Restore an individual file |
| `git revert COMMIT_ID` | Undo a commit while preserving history |
| `git switch main` | Return to the main branch |


---

## 12. Troubleshooting

### Error: `remote origin already exists`

This means that a remote repository called `origin` has already been configured.

Check the current remote:

```bash
git remote -v
```

If the URL is incorrect, update it:

```bash
git remote set-url origin https://github.com/USERNAME/REPOSITORY.git
```

### My branch is not visible on GitHub

A branch created locally will not appear on GitHub until you push it.

For example:

```bash
git switch add-triangle-area
git push -u origin add-triangle-area
```

### Git says there is nothing to commit

This usually means that there are no new changes to commit, or that the changes have already been committed.

Check:

```bash
git status
```

### I cannot push to GitHub

Check the following:

- Are you using the correct repository URL?
- Do you have permission to push to the repository?
- Have you authenticated with GitHub?
- Is your personal access token valid and sufficiently permissioned?
- Are you pushing the correct branch?

If you are contributing to someone else's repository without write access, you may need to fork the repository and create a pull request from your fork instead.

### My local main branch does not contain the merged changes

If the pull request was merged on GitHub, update your local branch:

```bash
git switch main
git pull origin main
```

---


**The aim is not just to write software that works today, but to create software that other people can understand, maintain, reuse and build upon in the future.**
