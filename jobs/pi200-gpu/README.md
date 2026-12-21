# One L4 job for the 846-pair checkpoint

Use Terminal in the extracted Pi200-GPU directory with Python 3.10 or newer. Use this package once. A second job would incur a separate charge.

1. Run `bash start.sh`. This installs the Hub client in a local virtual environment. Sign in at the login prompt if needed. The account needs permission to run Jobs and create and write a private dataset. The launcher uploads the payload to that dataset and passes your token to the Job as a secret. Keep the token private. Keep this directory and job.json until you retrieve results.
2. Wait for a job ID. You can close Terminal after submission. The script prints commands to check logs or cancel. Closing Terminal does not cancel a submitted job. If submission is uncertain check your Hugging Face Jobs page before trying again.
3. Run `bash fetch.sh` in this directory after completion or timeout. Return Pi200-return.zip. A partial archive is useful. If layer 10 did not finish, keep the last error lines without tokens. Check the results before removing your private dataset.

One NVIDIA L4, 7 hours maximum runtime, $5.60 in compute at $0.80/hour. Check [current pricing](https://huggingface.co/docs/hub/jobs-pricing) before submitting. The timeout does not cap account-wide spending or storage. No automatic resubmission. The outer ZIP contains a large seed to avoid paying for layers 0 through 9.

The shared binary elimination computes J and N lifts for the S³ resolution, with source degree up to 204 and comparison offset 203. It attempts layers 10 through 34 in order. Each completed layer is checked and uploaded separately. No guarantee of reaching 34. Large row updates use a CUDA table of six-row XOR combinations. Pivot selection and the remaining algebra run on the CPU. Exact products are compared with CPU results on 15 startup examples and selected live rows. Stage checks also compare with the previously computed primary differentials. No GPU speedup has been measured.

These data can supply naturality tests and a comparison with S⁵. We must verify the defining chain equations and geometric interpretation before counting exclusions. No new lower or upper bound follows just from running the job.
