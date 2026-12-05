# Lab Assignment 3 – Run checklist (Aarsham Shahzad, FA23-BSE-130)

Before you start, replace `aarsham` with your Docker Hub username in `Jenkinsfile` and `docker-compose.yml`.
Take each numbered screenshot when you reach it and paste it into the matching yellow box in the report.

1. Open the folder in VS Code → **Screenshot 1**
2. `pip install -r requirements.txt` then `python train.py` → **Screenshot 2**
3. Local inference:
   - Linux/Mac: `INPUT_FILE=test/input/cicd_build_test_data.csv OUTPUT_FILE=test/output/predictions.csv python inference.py`
   - Windows PowerShell: `$env:INPUT_FILE="test/input/cicd_build_test_data.csv"; $env:OUTPUT_FILE="test/output/predictions.csv"; python inference.py`
   → **Screenshot 3**
4. Create a GitHub repo `cicd-build-predictor` and push this folder (including model.pkl) → **Screenshot 4**
5. `docker build -t <user>/cicd-build-predictor:latest .` → **Screenshot 5**, then `docker images` → **Screenshot 6**
6. `docker compose up` → **Screenshot 7**, then show `test/output/predictions.csv` → **Screenshot 8**
7. Jenkins: on Docker Hub, go to Account settings → Personal access tokens → create one. Then in Jenkins add a credential (ID `dockerhub-creds`) → **Screenshot 9**. Create a Pipeline job using "Pipeline script from SCM" → **Screenshot 10**. Run it and capture Stage View → **11**, console → **12**, Docker Hub tags → **13**
8. GitHub: Settings → Secrets → Actions, add `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` → **Screenshot 14**. Push any change to main. Then capture the Actions run → **15** and the deploy log → **16**

If your Python is not 3.12, edit the versions in requirements.txt to match `pip freeze`, retrain, then build the image.
