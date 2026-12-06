# Recover a Magic Hour image in Apache Airflow

Run this example as a non-root user on a Linux ARM64 host with Docker and Python 3. It retrieves one PNG from a completed Magic Hour API image project and saves it to `output/magic-hour-image.png`. The API calls are read-only and spend no credits.

Save your [Magic Hour API key](https://magichour.ai/developer?tab=api-keys) in a regular file you own outside this directory. The commands below use `$HOME/.config/magic-hour/key`. Use `chmod 600` on your key file and update the path below if needed. Have the ID of a completed image project that contains one PNG.

From this directory, start Airflow 3.4.0. The container has no network access and does not mount your credential file.

```sh
umask 077
mkdir -p airflow dags exchange output
cp magic_hour_recover_completed_image.py dags/

docker run --rm -d --name magic-hour-airflow \
  --platform linux/arm64 \
  --user "$(id -u):0" \
  --network none --memory 6g --cpus 3 --pids-limit 240 \
  --security-opt no-new-privileges \
  -e AIRFLOW_HOME=/task/airflow \
  -e AIRFLOW__CORE__DAGS_FOLDER=/task/dags \
  -e AIRFLOW__CORE__LOAD_EXAMPLES=False \
  --mount "type=bind,src=$PWD/airflow,dst=/task/airflow" \
  --mount "type=bind,src=$PWD/dags,dst=/task/dags,readonly" \
  --mount "type=bind,src=$PWD/exchange,dst=/task/exchange,readonly" \
  --mount "type=bind,src=$PWD/output,dst=/task/output,readonly" \
  apache/airflow@sha256:42b86dd0bc6278860218cfff82fd5130e056a421a1e7e7a1ee79a824c19bcfb2 \
  standalone

docker exec magic-hour-airflow airflow dags list
```

If Airflow is still starting, run `docker exec magic-hour-airflow airflow dags list` again until `magic_hour_recover_completed_image` appears. Open a second terminal before starting the host helper. Run the helper from this directory and trigger the DAG in the second terminal within 100 seconds.

```sh
export MAGIC_HOUR_API_KEY_FILE="$HOME/.config/magic-hour/key"
export MAGIC_HOUR_IMAGE_PROJECT_ID="YOUR_IMAGE_PROJECT_ID"
python3 host_recover_completed_image.py
```

```sh
docker exec magic-hour-airflow airflow dags trigger magic_hour_recover_completed_image
docker exec magic-hour-airflow airflow dags list-runs --limit 1 magic_hour_recover_completed_image
```

Repeat the last command until the latest run shows `success`. Then open `output/magic-hour-image.png` on the host.

To run again, move the existing PNG and start the helper again before triggering the DAG. Stop the container when you are done. Docker removes the stopped container. Your PNG stays on the host. Keep the generated `airflow/` and `output/` folders private and out of commits.

```sh
docker stop magic-hour-airflow
```

The host helper uses your key for the [image project API](https://docs.magichour.ai/api-reference/image-projects/get-image-details) at `api.magichour.ai`. It downloads the PNG from `videos.magichour.ai` without the key. Airflow receives only the helper's success or error response and checks the saved file.
