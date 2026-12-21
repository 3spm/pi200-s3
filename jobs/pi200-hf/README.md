# One finite computation for π₂₀₀(S³)

Run the joint comparison for the left maps J and N on the S³ resolution through layer 20. There is one shared elimination per layer. The source extends through absolute degree 204 and the comparison resolution through 203. The shift pairs (degree, filtration) are (1, 1) for J and (3, 2) for N. The program keeps the complete admissible words in each lift. This will let us test naturality across the same unknown differentials and try to reconstruct the S⁵ comparison through filtration 19. The last layer supplies cancellations.

The computation is exploratory. It does not assume the test yields any new bound. If later arguments establish the four additional losses z15, z16, i19, i26 each at least one, the current sensitivity table would eliminate 91 of 846 pairs. This example measures a possible payoff, without predicting that the comparison will establish those losses.

## Run once from a Mac or Linux terminal

Unzip the download. In Terminal, type `cd ` with a space, drag the extracted directory into the window and press Return. Use Python 3.10 or later with venv. Then run

```sh
bash start.sh
```

This installs the Hugging Face client in a local virtual environment and uses your existing login or prompts for a token. Use your own account with permission to start Jobs and write to a new private dataset. Paste a token only into the Hugging Face login prompt. Decline adding it to Git credentials if asked. Keep the folder with job.json for retrieval.

Starting uploads only payload.zip (source, input matrices and checksums) to a new private dataset under your account. The launcher passes the Hugging Face token to the job as a secret so the job can read inputs and write results. The job uses the standard Python 3.12 Bookworm image and the Hugging Face client. The local launch script is the only part that submits a job. There is no auto-relaunch. You can close Terminal when it prints the job ID.

The single job uses cpu-upgrade, 8 vCPUs and 32 GB RAM. The code uses C++ threads and integer XOR. It has no CUDA path. With a 20-hour timeout and the [published compute rate](https://huggingface.co/docs/hub/jobs-pricing) of $0.03 per hour, 20 hours of compute would be $0.60. The timeout limits runtime. Recheck the rate and any separate storage costs before starting. Completion time is unknown. The [Jobs documentation](https://huggingface.co/docs/huggingface_hub/guides/jobs) covers account access and logs.

## Collect the result

Each new layer from 10 to 20 is saved separately in the private dataset after structural checks. The first ten layers are rebuilt to avoid transferring a gigabyte-scale restart file. Their comparison data must match the reference digests. The program checks dimensions, the stage file structure and the primary differential overlap. It checks records for both comparison maps against the supplied generator files. These checks do not prove the geometric comparison.

After the job stops, in the same extracted folder run

```sh
bash fetch.sh
```

Send **Pi200-return.zip** back to the project. Eleven new layers is a full run. Partial results work too. If nothing was uploaded, keep the last lines of the job log and omit credentials. The launcher prints commands for logs and cancellation. To stop spending early, use the printed cancel command or cancel on the Jobs page. Closing the terminal after submission leaves the job running. Keep the private dataset until the return file has been checked.

The local preflight checked the executable against saved data. No cloud launch or paid test was performed when preparing this package.
