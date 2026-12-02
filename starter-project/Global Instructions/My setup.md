# My setup

Your answers to the starter kit setup questions. The `kit-setup` and `kit-update` skills read and write this file; you can edit it too. One `key: value` per line; text after `#` is a comment. This is the only personal file of the kit: it stays in your AI project and never goes into the kit repository.

kit_version:              # date of the kit release last applied (YYYY-MM-DD); set by kit-setup and kit-update
name:                     # optional: how Claude addresses you; used nowhere else
computer:                 # windows or mac
projects_path:            # absolute path of your AI projects folder, e.g. C:\Users\me\Documents\AI Projects or /Users/me/Documents/AI Projects
sync_service:             # Google Drive, iCloud Drive, OneDrive, Dropbox or none
code_path:                # required: folder for Git repositories, outside any sync service, e.g. C:\Users\me\Code or /Users/me/Code
github_backup:            # yes or no: routine backup with the git-backup skill (commit, repair, push)
github_account:           # if github_backup: your GitHub user name
vault:                    # yes or no: installs archive-this for durable notes
vault_path:               # if vault: where notes go; default <projects_path>/Knowledge vault/Notes
vault_drive_folder_id:    # optional: if the vault is a Google Drive folder, its ID (the last part of the folder's address in the browser); notes are then saved through the Google Drive connector
reply_language:           # mine (reply in the language I write in) or english
correspondence_language:  # optional: a language other than English you write formal letters in, e.g. German; empty for none
currency_examples:        # optional: the currencies you use, as ISO 4217 codes; empty for none
update_check:             # monthly or off: whether a scheduled task checks for kit updates
kit_repo:                 # kit repository URL, without any token
kit_token:                # optional: read-only token for a private kit repository; never share or copy it
skills:                   # comma list of installed skills; maintained by kit-setup and kit-update
