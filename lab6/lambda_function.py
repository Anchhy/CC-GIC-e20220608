"""Lab 6 S3 organizer. Handler: lambda_function.lambda_handler.

Use with S3 ObjectCreated events on a dedicated lab bucket.
Root uploads are copied into extension folders and then removed from the root.
"""
from collections import Counter
from urllib.parse import unquote_plus

import boto3

s3 = boto3.client("s3")


def lambda_handler(event, context):
    changed = set()
    for record in event.get("Records", []):
        if not record.get("eventName", "").startswith("ObjectCreated:"):
            continue
        bucket = record["s3"]["bucket"]["name"]
        obj = record["s3"]["object"]
        key = unquote_plus(obj["key"])
        # Ignore copies created by this function and all nested uploads.
        if not key or "/" in key:
            continue
        stem, _, suffix = key.rpartition(".")
        folder = suffix.lower() if stem and suffix else "other"
        target = f"{folder}/{key}"
        source = {"Bucket": bucket, "Key": key}
        try:
            info = s3.head_object(**source)
        except s3.exceptions.ClientError as exc:
            if exc.response["Error"]["Code"] in ("404", "NoSuchKey"):
                continue
            raise
        etag = info["ETag"]
        if obj.get("eTag", "").strip('"') not in ("", etag.strip('"')):
            continue
        s3.copy_object(Bucket=bucket, Key=target, CopySource=source,
                       CopySourceIfMatch=etag)
        s3.delete_object(**source, IfMatch=etag)
        print(f"S3 moved {key} to {target}")
        changed.add(bucket)

    for bucket in sorted(changed):
        counts = Counter()
        pages = s3.get_paginator("list_objects_v2").paginate(Bucket=bucket)
        for page in pages:
            for item in page.get("Contents", []):
                folder, sep, name = item["Key"].partition("/")
                if sep and name and not name.endswith("/"):
                    counts[folder] += 1
        for folder, count in sorted(counts.items()):
            print(f"We have {count} {folder} file(s).")
