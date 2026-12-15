# Cloud Lab 6 Submission — S3 Events with AWS Lambda

Copy this template to `cc-lab-YOUR_ID/lab6/README.md` in your own repository. Follow [the instructions](lab6-instruction.md). Put your screenshots in `lab6/images/` and your function code in `lab6/lambda_function.py`.

- **Student name:** ET Anchhy
- **Student ID:** e20220608
- **Learner Lab user name:** ET_ANCHHY
- **Bucket name:** `my-bucket-434604484084`
- **Date completed:** 10/12/2026

---

## Files sorted by type

![Uploaded file moved into its type folder](images/01-s3-organized.png)

Which files did you upload, and which folders did the function create?

I uploaded two files to `my-bucket-434604484084`: `ET_ANCHHY_e20220608.png` and `ET_ANCHHY_e20220608.txt`. The Lambda function created two folders (`png/` and `txt/`) and moved each file into the folder matching its extension (`png/ET_ANCHHY_e20220608.png` and `txt/ET_ANCHHY_e20220608.txt`).

## CloudWatch logs

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

My function code is in [lambda_function.py](lambda_function.py).

---

## Questions

1. Describe, step by step, what happens from the moment you click **Upload** until the log line appears in CloudWatch. Name each AWS service involved.

   1. Uploading a file (such as `ET_ANCHHY_e20220608.png`) stores the object in **Amazon S3** (`my-bucket-434604484084`) via a `PUT` operation.
   2. **Amazon S3** detects the `PUT` event and invokes the **AWS Lambda** function (`educative-lambda-function`) with the event details (bucket name and object key).
   3. **AWS Lambda** assumes the **AWS IAM** role `LabRole`, runs the Python 3.12 code, copies the object into its type prefix (`png/` or `txt/`) in **Amazon S3**, deletes the original root object, and lists the bucket contents to count files by type.
   4. **AWS Lambda** streams the function's `print()` output and runtime logs to **Amazon CloudWatch Logs** under `/aws/lambda/educative-lambda-function`.

2. Why was the trigger limited to **PUT** events? What would happen with **All object create events**?

   The function moves each uploaded file by calling S3's `CopyObject` API, which generates an `ObjectCreated:Copy` event rather than `ObjectCreated:Put`. Limiting the trigger to **PUT** events ensures Lambda only runs when a user uploads a new file. If **All object create events** were selected, `CopyObject` would trigger the function again, causing repeated or recursive invocations.

3. The function uses `LabRole`. Which two permissions does this role need for the function to work?

   - **Amazon S3 permissions** (`s3:GetObject`, `s3:PutObject`, `s3:DeleteObject`, and `s3:ListBucket`) to read, copy, delete, and list objects in the bucket.
   - **Amazon CloudWatch Logs permissions** (`logs:CreateLogGroup`, `logs:CreateLogStream`, and `logs:PutLogEvents`) so Lambda can write execution logs and `print()` output to CloudWatch.

4. You never started or stopped a server in this lab. Who runs your code, and what do you pay for?

   **AWS Lambda** (AWS's serverless compute service) manages and runs the underlying compute environment automatically whenever an event triggers the function. You pay only for the **number of requests (invocations)** and the **compute duration** (measured in milliseconds and scaled by the allocated memory)—you do not pay for idle server time when no code is running.

## Problems and how I solved them (optional)

## AI note (optional)

One suggestion an AI tool gave you and how you checked it.

## Clean up

- [ ] Lambda function deleted.
- [ ] S3 bucket emptied and deleted.
