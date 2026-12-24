#!/usr/bin/env python3
"""List every video in a public Frame.io share link: name, size, seconds, download URL (TSV on stdout).
usage: fio_list.py https://f.io/XXXX"""
import json, re, sys, urllib.request

API = "https://api.frame.io/graphql"
Q_COLL = """query C($shareId: ID!, $folderId: ID, $assetType: ChildAssetTypeInput, $page: PageInput!) {
  share(by: {shareId: $shareId}) { id ... on Share {
    collectionAssets(page: $page, assetType: $assetType, folderId: $folderId) {
      pageInfo { endCursor hasNextPage } nodes { id } } } } }"""
Q_ASSETS = """query A($shareId: ID!, $ids: [ID!]!, $page: PageInput!) {
  share(by: {shareId: $shareId}) { id assets(filter: {assetIds: $ids}, page: $page) {
    nodes { id name ... on VideoAsset { media { id duration original { downloadUrl filesizeInBytes } } } } } } }"""


def gql(share, query, variables):
    import base64
    req = urllib.request.Request(API, data=json.dumps({"query": query, "variables": variables}).encode(), headers={
        "content-type": "application/json", "accept": "*/*",
        "apollographql-client-name": "web-app",
        "x-frameio-share-authentication": base64.b64encode(share.encode()).decode(),
        "origin": "https://next.frame.io", "user-agent": "Mozilla/5.0"})
    j = json.load(urllib.request.urlopen(req, timeout=60))
    if j.get("errors"):
        sys.exit(f"frame.io error: {j['errors']}")
    return j["data"]["share"]


def children(share, folder, kind):
    out, after = [], None
    while True:
        page = {"first": 200}
        if after:
            page["after"] = after
        c = gql(share, Q_COLL, {"shareId": share, "folderId": folder, "assetType": kind, "page": page})["collectionAssets"]
        out += [n["id"] for n in c["nodes"]]
        if not c["pageInfo"]["hasNextPage"]:
            return out
        after = c["pageInfo"]["endCursor"]


def main(link):
    final = urllib.request.urlopen(urllib.request.Request(link, headers={"user-agent": "Mozilla/5.0"}), timeout=60).geturl()
    m = re.search(r"/share/([0-9a-f-]{36})(?:/([0-9a-f-]{36}))?", final)
    if not m:
        sys.exit(f"not a share link: {final}")
    share, top = m.group(1), m.group(2)
    folders, ids = [top], []
    while folders:
        f = folders.pop()
        ids += children(share, f, "FILE")
        folders += children(share, f, "FOLDER")
    for i in range(0, len(ids), 50):
        nodes = gql(share, Q_ASSETS, {"shareId": share, "ids": ids[i:i + 50], "page": {"first": 50}})["assets"]["nodes"]
        for n in nodes:
            o = ((n.get("media") or {}).get("original")) or {}
            if o.get("downloadUrl"):
                print(f"{n['name']}\t{o.get('filesizeInBytes')}\t{round(n['media'].get('duration') or 0)}\t{o['downloadUrl']}")


if __name__ == "__main__":
    main(sys.argv[1])
