# Django + scikit-learn experiment

This repository combines an early Django 2.2-generated backend shell with a scikit-learn notebook. The notebook in [research/model_training.ipynb](research/model_training.ipynb) trains random forest and extra-trees classifiers on an income classification dataset and saves preprocessing/model artifacts. The backend currently defines only the administrative URL: **there is no prediction endpoint or validated deployment**.

## Security and local-only configuration

The original settings included a checked-in development secret and always enabled debug mode. On the review branch, the key must be supplied via the environment and debug is opt-in; allowed hosts are explicitly configurable. The historical key remains in Git history. If it was ever reused in a real deployment, rotate it immediately and invalidate affected sessions/tokens. Do not use development settings as production settings.

```bash
export DJANGO_SECRET_KEY="$(python -c 'import secrets; print(secrets.token_urlsafe(48))')"
export DJANGO_DEBUG=1        # Local development only
export DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1
```

Run the configuration checks with `python -m unittest discover -s tests` (standard library only, no service started).

To continue the project, first migrate the historical Django code to a supported version, record a reproducible dependency environment and run Django's checks and migration tests before starting a server. The original scaffold was generated with Django 2.2.4; no supported dependency lock or end-to-end runtime has been established.

## Research limitations

The notebook's split and artifacts are learning exercises, not evaluated income predictors for real decisions. The notebook's categorical encoders only understand training categories and may fail on unseen input; validation should test unseen categories, missing values, preprocessing fitted strictly on training data, held-out performance and subgroup limitations before exposing any demo. Do not load untrusted pickle/joblib files. Do not use income prediction for actual employment, lending, eligibility or other consequential decisions.

## Next milestone

Use a small synthetic inference fixture (not personal records) to test a versioned preprocessing contract, then add a local demonstration endpoint if desired. Keep the notebook and model provenance separate from application code, and document which model/environment produced every artifact. The checked-in application does not yet perform inference.
