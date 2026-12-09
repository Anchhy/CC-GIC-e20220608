# Lab 3 Challenge — Secure and Manage an Amazon S3 Bucket

- **Student name:** ET Anchhy
- **Student ID:** e20220608
- **Learner Lab user name:** ET_ANCHHY
- **S3 bucket name:** `clab-datastore-e20220608`
- **Region:** US East (N. Virginia) `us-east-1`
- **Date completed:** 10/12/2026

## 1. Provision the S3 Bucket

![S3 bucket name and Region](images/01-bucket.png)

## 2. Configure Object Ownership and Security

Object ownership is configured as **Bucket owner preferred** with **ACLs enabled**.

![Object Ownership settings](images/02-object-ownership.png)

## 3. Implement a Public Access Policy

The bucket policy allows public read access only to objects in the `public/` folder.

![Bucket policy editor](images/03a-bucket-policy.png)

In `bucket-policy.json`, the `Resource` line (`arn:aws:s3:::clab-datastore-e20220608/public/*`) limits the public-read permission to objects in the `public/` folder.

The `public/index.html` object is accessible through its object URL.

![Public index object and browser test](images/03b-public-object.png)

A private object outside `public/` is denied.

![Private object AccessDenied result](images/03c-private-object.png)

## 4. Enable Object Versioning

Bucket versioning is enabled.

![Bucket versioning enabled](images/04-versioning.png)

## 5. Set Up the Lifecycle Policy

The lifecycle rule applies to all objects and transitions noncurrent versions to **S3 Standard-IA** after **30 days**.

![Noncurrent version lifecycle rule](images/05-lifecycle.png)

## Questions

1. **Why was it needed to turn off parts of Block Public Access, and why are objects outside `public/` still safe?**  
   Block Public Access can prevent a bucket policy from granting public access. I turned off the relevant blocking settings so the policy could allow public reads. The policy grants only `s3:GetObject` on objects under `public/*`; it does not grant access to objects elsewhere in the bucket or permission to upload files. I confirmed that a private object outside `public/` was denied.

2. **What is a noncurrent version? Give an example.**  
   A noncurrent version is an older copy of an object that S3 retains after it is replaced or deleted when versioning is enabled. For example, if I replace `public/index.html` with an updated copy under the same key, the original is retained as a noncurrent version and the updated copy becomes current.

3. **Why move noncurrent versions to S3 Standard-IA instead of deleting them?**  
   Standard-IA keeps older versions available for recovery or reference while reducing storage costs for versions I do not expect to access often. Deleting them would remove that recovery option. Accessing Standard-IA objects can incur retrieval charges.
