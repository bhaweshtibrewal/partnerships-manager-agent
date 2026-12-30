# Worked example: Company A's listings recheck and first partner brief

Invented company, invented numbers, invented directories. Company A makes a file sync tool.

## Inputs

A register with four rows:

```
directory,url,api_url,expect
Directory One,https://dir-one.example/tools/file-sync,,
Directory Two,https://dir-two.example/p/file-sync,,
Registry Three,,https://registry-three.example/v0/search?q=file-sync,file-sync
Store Four,https://store-four.example/apps/file-sync,,
```

## Recheck

```
python3 scripts/listing_recheck.py register.csv --out recheck-2026-02-10.csv
4 listings checked, 2 not proven live
```

| Directory | State | Proof |
|---|---|---|
| Directory One | live | page 200, 2026-02-10T09:12:04Z |
| Directory Two | missing | page 404, 2026-02-10T09:12:05Z |
| Registry Three | live | API 200, name found, 2026-02-10T09:12:05Z |
| Store Four | unverified (blocked) | page 403, 2026-02-10T09:12:06Z |

Store Four stays unverified. A person opens it in a browser and records what they see.

## Directory Two

The listing was removed. The rules page fetched today says listings need a working install link. Company A's moved
last month. That is the likely cause: the directory gave no reason. The tick table shows one false tick ("install link works"). Fix: update the link. A go request goes to the
owner: act = form update, cost = free.

## First partner candidate

A note-taking tool. Fit score: shared buyer 2 (both sell to small design teams), integration value 2 (users ask to
attach synced files to notes; three support tickets quoted), effort 1 (their API has no file field yet), reach 1.
Total 6 of 8, shared buyer at 2. It goes to a brief.

The brief proposes one milestone: a file link preview in notes, built by Company A. Terms needed: none for a first
call. The owner says yes to a call. The intro email is a draft for the owner to send.

## Hand-back

- Register with timestamped proof and two open actions.
- One go request (Directory Two update).
- One partner brief draft and one intro email draft.
- To `contracts-manager-agent`: nothing yet; flagged for when terms come up.
