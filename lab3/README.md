# Cloud Lab 3 Submission — AWS Storage Options

Screenshots and answers for the AWS Storage Options lab.

- **Student name:** ET Anchhy
- **Student ID:** e20220608
- **Learner Lab user name:** ET_ANCHHY
- **Date completed:** Not recorded.

---

## Part 2.1 — Amazon S3

### Bucket list

![S3 bucket list](images/01-s3-bucket-list.png)

### Uploaded files

![Objects in the bucket](images/02-s3-objects.png)

### Static website

![Static website in the browser](images/03-s3-website.png.png)

---

## Part 2.2 — Amazon EBS

### Volumes page

![Backup Volume in use](images/04-ebs-volumes.png)

### Attached volume (`lsblk`)

![lsblk output](images/05-ebs-lsblk.png)

Which device name did your volume get (`xvdf`, `nvme1n1`, ...)?

The volume appeared as **`/dev/nvme1n1`**. The `lsblk` screenshot shows it as a
100 GiB disk, separate from the 8 GiB root disk, `/dev/nvme0n1`. The terminal also
shows it being formatted as ext4 and mounted at `/mnt/my-ebs-volume`.

### File read on instance-2

![testfile.txt on instance-2](images/06-ebs-second-instance.png)

**Evidence note:** this screenshot shows AWS CloudShell rather than a confirmed
connection to `instance-2`, and it does not show the contents of `testfile.txt`.
A screenshot of the file being read on `instance-2` is still needed to verify the transfer.

---

## Part 2.3 — Amazon EFS

### File system and mount targets

![MyFS file system details](images/07-efs-file-system.png)

### File created on instance-1

![Writing the file on instance-1](images/08-efs-write.png)

### File listed on instance-3

![Reading the file on instance-3](images/09-efs-read.png)

**Evidence note:** the console screenshot shows the file system named `MyFS`, but
its mount targets are not visible. Both terminal screenshots show the same host,
`ip-172-31-15-139`, in `~/efs-utils` after `cd /home/ubuntu/efsmount` failed.
They do not yet verify that the file was written on EFS and read from `instance-3`.

---

## Questions

### 1. After you turned on static website hosting, the endpoint first answered **403 Forbidden**. Why, and what changed after you added the bucket policy?

Turning on static website hosting does not automatically make the files public.
The browser's anonymous request did not have permission to read the website objects,
so S3 returned **403 Forbidden**.

The bucket policy granted public `s3:GetObject` access to the objects in the bucket.
With the relevant bucket and account Block Public Access settings allowing that
policy, the browser could read `index.html` and the website's images. This grants
read access, not permission to upload or delete files.
[AWS: website access permissions](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteAccessPermissionsReqd.html).

### 2. `testfile.txt` was still there after you moved **Backup Volume** to `instance-2`. What would have happened to a file saved on `instance-1`'s **root** volume after terminating `instance-1`?

With the usual **Delete on termination** setting enabled, terminating `instance-1`
would delete its root EBS volume and the file stored on it. If that setting were
disabled, the root volume and file would remain and the volume could be attached
to another instance. A snapshot or another backup could also preserve a copy.
The separate Backup Volume keeps its data when detached and reattached because
detaching a volume does not erase it.
[AWS: volume persistence after termination](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/preserving-volumes-on-termination.html),
[AWS: using an existing EBS file system](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-using-volumes.html).

### 3. Why did you run `mkfs` on `instance-1` but not on `instance-2`?

The new EBS volume was an empty block device, so `sudo mkfs -t ext4 /dev/nvme1n1`
created a file system before it could be mounted and used on `instance-1`.
After moving the volume to `instance-2`, the ext4 file system and its files would
already exist. Only mounting that existing file system is needed. Running `mkfs`
again would reformat the volume and destroy the existing data.
[AWS: formatting and mounting EBS volumes](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-using-volumes.html).

### 4. Why could `instance-1` and `instance-3` use the EFS file system at the same time, when an EBS volume had to be detached first? Why did they have to be in the subnets of the mount targets?

EFS provides a shared network file system over NFS, so several instances can mount
the same file system and access its files at the same time. The **gp3** EBS volume
used in this lab attaches to one instance at a time, so it must be unmounted and
detached before another instance can use it.
[AWS: how EFS works](https://docs.aws.amazon.com/efs/latest/ug/how-it-works.html),
[AWS: EBS Multi-Attach support](https://docs.aws.amazon.com/ebs/latest/userguide/ebs-volumes-multi.html).

The instances need network access to an EFS mount target, with NFS traffic allowed
on **TCP port 2049**. Using the lab's selected subnets provides mount targets in
the instances' Availability Zones. Being in exactly the same subnet is not an EFS
requirement: instances in other subnets in the same Availability Zone can share
that mount target when routing and security rules allow access.
[AWS: mount targets and Availability Zones](https://docs.aws.amazon.com/efs/latest/ug/accessing-fs.html),
[AWS: EFS network access](https://docs.aws.amazon.com/efs/latest/ug/network-access.html).

### 5. For each need, choose S3, EBS or EFS and give one reason: (a) a website's images, (b) the disk of a database server, (c) a folder shared by several web servers.

| Need | Service | Reason |
| --- | --- | --- |
| (a) A website's images | [Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) | Object storage suits static image files that a website retrieves by URL. |
| (b) The disk of a database server | [Amazon EBS](https://docs.aws.amazon.com/whitepapers/latest/aws-overview/storage-services.html#amazon-elastic-block-store) | Persistent block storage provides the low latency needed for frequent database reads and writes. |
| (c) A folder shared by several web servers | [Amazon EFS](https://docs.aws.amazon.com/efs/latest/ug/how-it-works.html) | Multiple servers can mount the same file system and share its files. |

## AI note

AI assistance was used to draft the storage explanations. The EBS device name was
checked against the `lsblk` screenshot, and the explanations were checked against
the AWS documentation linked in the answers. Screenshot gaps are noted above.

## Clean up

- [ ] Instances `instance-1`, `instance-2`, `instance-3` terminated.
- [ ] `clab-efs` and **Backup Volume** deleted.
- [ ] Security groups `efs-sg` and `ec2instances-sg` deleted.
- [ ] S3 bucket emptied and deleted.
