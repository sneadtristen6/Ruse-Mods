<!-- This page is made by tools/make_page.py from index.toml, tools/page_layout.toml and tools/page_template.md.
     Change those and run `python tools/make_page.py`; changes made here by hand are lost the next time. -->

<h1 align="center">R.U.S.E. Community Mods for RUSE Launcher, the Free Mod Manager</h1>

<p align="center">
  <a href="https://rusemods.com/mods"><b>Browse all {{COUNT}} mods on RuseMods.com</b></a> &nbsp;·&nbsp;
  <a href="https://rusemods.com/install-and-play">Installation guide</a> &nbsp;·&nbsp;
  <a href="https://github.com/sneadtristen6/R.U.S.E-2.0-Project">R.U.S.E. 2.0 Project on GitHub</a>
</p>

<p align="center">
  <b>To play mods:</b> <a href="https://github.com/sneadtristen6/R.U.S.E-2.0-Project/releases/download/launcher-v1.1.0.1/RUSE-Launcher-Setup-1.1.0.1.exe"><b>Get RUSE Launcher 1.1.0.1</b></a>
  &nbsp;&nbsp;·&nbsp;&nbsp;
  <b>To make mods:</b> <a href="https://github.com/sneadtristen6/R.U.S.E-2.0-Project/releases/download/studio-v1.1.0.1/RUSE-Studio-Setup-1.1.0.1.exe"><b>Get RUSE Studio 1.1.0.1</b></a>
  <br><sub>Windows · needs R.U.S.E. on Steam · both free</sub>
</p>

<p align="center">
  <img src="assets/banner.svg" width="100%" alt="R.U.S.E. 2.0 community mods: {{COUNT}} mods for RUSE Launcher">
</p>

<p align="center">
  <a href="#how-to-install"><b>How to install</b></a> &nbsp;·&nbsp;
  <a href="#try-these-first"><b>Try these first</b></a> &nbsp;·&nbsp;
  <a href="#find-a-mod"><b>Find a mod</b></a> &nbsp;·&nbsp;
  <a href="#whats-new"><b>What's new</b></a> &nbsp;·&nbsp;
  <a href="#made-a-mod-add-it-here"><b>Add your mod</b></a> &nbsp;·&nbsp;
  <a href="https://github.com/sneadtristen6/Ruse-Mods/releases"><b>All downloads</b></a>
</p>

## How to install

You can [try RUSE Launcher in your browser](https://rusemods.com/launcher-demo) to see how the mod manager works before downloading it.

1. Get **[RUSE Launcher](https://github.com/sneadtristen6/R.U.S.E-2.0-Project/releases/download/launcher-v1.1.0.1/RUSE-Launcher-Setup-1.1.0.1.exe)** and open it.
2. Every mod on this list is a row in the Launcher's **All mods**, on the right. Tick the mods you want, then press
   **Add these to a mod set** above the list. A mod not on your PC yet downloads first, and the Launcher checks that
   it is the mod and the version this list names.
3. Put them in order on the left: where two mods change the same thing, the lower one wins.
4. Pick the set and press **Play**. The Launcher builds a separate modded copy of the game and starts it; your Steam
   game stays as it is.

Offline test tools are in their own group (**Test tools** in the Launcher) and come in only when you tick them.

Or press **Download** on any mod below and drop the `.rdepot` file on the Launcher's window (or use **Add a mod
file…**).

<details>
<summary>How the mods on this list were checked</summary>

For release 1.0 of the apps every package was remade in the new `.rdepot` form and compared with its old file.
Before that, in their old form, the original 74 were checked for builds with no errors on Steam build 24670294. R.U.S.E. Field Manual 1.1.4
passed the list's check and the Launcher's package check, was built here with no errors, and was tried in the game here
with no crash.
Formations was built with no errors and played in skirmish here. Foreign Volunteers 1.0.1 was built with no errors
here, but not yet played (1.0.0 was played in a Battle here). R.U.S.E. Reforged 1.2.0 was built with no errors
here, alone and beside Pinnacle Map Pack, but not yet played (1.0.2 was played in skirmish here against the computer).

The picture cards are drawings made for this list to show what each mod does; they are not screenshots from the game.

</details>

## Try these first

Not sure where to start? Try one of these. Click a card to read what the mod does; its Download button is right there.

{{PICKS}}

## Make your own: Battle Forge

New in RUSE Studio 1.1: campaign missions, operations and battles of your own. Type "5 tiger", click where they stand, right click where
they go, say what happens when, and watch it in the **Preview**. An example shows how it's done:
[the D-Day landing](https://github.com/sneadtristen6/R.U.S.E-2.0-Project/wiki/Example-D-Day). When it's good, [add it here](#made-a-mod-add-it-here).

<table>
<tr>
<td align="center" valign="top"><img src="assets/battle-forge.jpg" width="400" alt="RUSE Studio's Battle Forge: the D-Day landing, with the Rangers on the beach and their arrow to the crossroads"><br><sub>Click where they stand, right click where they go</sub></td>
<td align="center" valign="top"><img src="assets/battle-forge-preview.jpg" width="400" alt="RUSE Studio's Battle Forge: the Preview plays the battle on the map, with its message and the timeline under it"><br><sub>The Preview plays it on the map</sub></td>
</tr>
</table>

## Find a mod

**{{COUNT}} mods in {{SECTIONS_COUNT}} sections.** Click a section to jump to it.

{{NAV}}

## What's new

{{NEW}}

{{SECTIONS}}

## The mods are on Nexus too

I put the mods from this list up on [Nexus Mods](https://www.nexusmods.com/games/ruse), so they're easier to find.

I didn't make these mods, except Formations and part of Foreign Volunteers. I run the R.U.S.E. 2.0 Project and I only posted them. Each one is its
maker's own independent work, and every page says who made it.

Is one of them yours, and would you rather have it on Nexus yourself? DM me on Nexus, I'm
[Xul6x3](https://www.nexusmods.com/profile/Xul6x3). I'll happily take my page down and change everything over for you.

## Made a mod? Add it here

1. In RUSE Studio, export your mod, then press **Publish**: it opens the **[Add my mod](https://github.com/sneadtristen6/Ruse-Mods/issues/new?template=add-mod.yml)** form filled in, and saves a `.zip` of your mod. Up to 25 MB, drag the `.zip` into the form. Bigger than that, see [Sending a mod bigger than 25 MB](#sending-a-mod-bigger-than-25-mb) below. (An older `.rmod` mod? Open the form yourself and attach it in a `.zip`.)
2. Tell us what the mod does, what it changes, and what its code does. An automatic check reads the file (it never runs anything in it) and comments within a few minutes.
3. We read the form, try the mod, and add it. It then shows up in every player's Launcher, with your name on it.

What can go on the list, and what can't: **[the guidelines](GUIDELINES.md)**. In short: no programs for Windows and nothing that runs on your PC outside the game, nothing that changes the game's install, changes to the game's own scripts only when explained, offline test tools only in their own group, and only what you have the right to share.

### Sending a mod bigger than 25 MB

GitHub takes files up to 25 MB in the form. A bigger one shows "Failed to upload", and nothing reaches us. For a bigger
mod, put the file on a release of your own on GitHub (free, all in the browser):

1. Make a public repository: open [github.com/new](https://github.com/new), give it any name (for example
   `my-ruse-mods`), choose **Public**, tick **Add a README file**, and press **Create repository**.
2. On it, open **Releases**, then **Create a new release** (or go to `github.com/<you>/<repository>/releases/new`).
   Under **Choose a tag**, type the version, for example `v0.1.0`, and pick **Create new tag**. Give it your mod's
   name as the title.
3. Drag your mod's `.zip` into the box at the bottom (**Attach binaries**), wait until it has uploaded, and press
   **Publish release**.
4. Under **Assets**, right-click the `.zip` and copy its link. It looks like
   `https://github.com/<you>/<repository>/releases/download/v0.1.0/<your mod>.zip`.
5. Paste that link under **The mod file** in the [Add my mod](https://github.com/sneadtristen6/Ruse-Mods/issues/new?template=add-mod.yml)
   form. Already sent the form? Edit your issue (the **...** menu on it, then **Edit**) and paste the link there:
   the automatic check reads it when the issue is edited. It doesn't read links in comments.

There's no size limit on a mod's file. The check reads only links to files on GitHub (a release, or a file attached
here). Keep your release up until your mod is on the list. After that, we keep our own copy on the list's releases,
with your name as its author.

Experienced with GitHub? A pull request that adds your entry to `index.toml` works too; we run the same check on it before merging (`python tools/check_submission.py <your mod>`).

## Copies and copyright

Each mod on this list is its maker's work and its maker's responsibility: by sending it, the maker says they have the
right to share everything in it. We host mods as they are sent and don't check where their content comes from.
If a rights holder asks us to take something down, it is taken down.

Every mod on this list is kept as a copy on R.U.S.E. 2.0's own GitHub releases, with its maker's OK, so the Launcher
can check and install it. If you think a mod here uses your work without permission, use GitHub's own copyright
process or email sneadtristen6@gmail.com; we answer within 7 days.

This list is live: the Launcher reads it from here, so a mod added here shows up without updating the Launcher.

**Credits for models in these mods:** the R.U.S.E. Field Manual's KV-2 is "KV-2" by mamont nikita
(downloadfree3d.com), as nickgit credits it.
