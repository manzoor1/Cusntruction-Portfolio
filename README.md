# Paree Construction portfolio

React 18 / TypeScript / Vite / Tailwind frontend with a Django REST Framework backend. Local development uses SQLite; deployment uses Supabase Postgres and Supabase Storage.

## Development setup

### Backend

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations portfolio
python manage.py migrate
python manage.py seed
python manage.py createsuperuser
python manage.py runserver
```

The public portfolio runs at `http://127.0.0.1:5173/`. Paree's branded staff login is at `http://127.0.0.1:5173/login/`; after login, manage projects and view enquiries at `/dashboard/`. Sign in with a Django staff or superuser account created above. Staff can add and edit projects, upload or replace images, change statuses, publish/unpublish entries, delete non-seed entries, and review incoming enquiries. Seeded profile entries are protected from deletion. The Django built-in admin remains available at `/admin/` for maintenance.

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Build for production with `npm run build`.

## API

- `GET /api/projects/` — approved projects
- `POST /api/auth/login/` — staff sign-in; returns an API token
- `POST /api/auth/logout/` — revoke the signed-in token
- `POST /api/projects/` — staff-only multipart project create; image optional and limited to 5 MB
- `PATCH /api/projects/{id}/` — staff-only project content, status and publish updates
- `DELETE /api/projects/{id}/` — staff-only; seeded projects cannot be deleted
- `GET /api/team/`, `GET /api/tools/`, `GET /api/stats/`
- `POST /api/enquiries/` — public enquiry submission
- `GET /api/enquiries/` — staff-only enquiry inbox
- `PATCH /api/enquiries/{id}/` — staff-only `New` / `Contacted` status update

## Deployment notes

### Supabase setup

1. Create a Supabase project and a Storage bucket. Set the bucket to **Public** so approved portfolio images can be displayed without signed URLs. Set `SUPABASE_STORAGE_BUCKET` to the exact bucket ID shown in Supabase (the working local configuration currently uses `Project image`).
2. In Storage settings, enable S3 Protocol and create an access key and secret. Keep both values private.
3. In **Connect**, copy the **Transaction pooler** PostgreSQL URI for the Vercel backend. It should use port `6543`; URL-encode special characters in the database password.

### Vercel setup

Import the same Git repository as **two Vercel projects**:

1. **Frontend:** set Root Directory to `frontend`, framework to Vite, build command to `npm run build`, output directory to `dist`. Set `VITE_API_BASE_URL` to the backend project's `https://…vercel.app` URL.
2. **Django API:** set Root Directory to `backend`. Vercel detects Django from `manage.py`. Add the environment variables below, then deploy. Add the final frontend Vercel domain to `DJANGO_CORS_ALLOWED_ORIGINS` and redeploy the backend. Add any custom API domain to `DJANGO_ALLOWED_HOSTS`.

Backend environment variables:

```text
DJANGO_DEBUG=0
DJANGO_SECRET_KEY=<long random secret>
DJANGO_ALLOWED_HOSTS=.vercel.app
DJANGO_CORS_ALLOWED_ORIGINS=https://<your-frontend>.vercel.app
DATABASE_URL=<Supabase transaction-pooler URI on port 6543>
SUPABASE_STORAGE=1
SUPABASE_URL=https://<project-ref>.supabase.co
SUPABASE_STORAGE_BUCKET=Project image
SUPABASE_S3_ENDPOINT=<endpoint copied from Supabase Storage S3 settings>
SUPABASE_S3_ACCESS_KEY_ID=<Supabase Storage S3 access key>
SUPABASE_S3_SECRET_ACCESS_KEY=<Supabase Storage S3 secret>
SUPABASE_S3_REGION=<region shown in Supabase Storage S3 settings>
```

Never put the database URI, Django secret, or Supabase S3 secret in frontend variables. Only `VITE_API_BASE_URL` belongs in the frontend build.

After the backend is deployed, run migrations and seed the portfolio **once** from a trusted local terminal configured with the same `DATABASE_URL` and deployment settings:

```powershell
cd backend
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py createsuperuser
```

The frontend's `/login/` uses that Django staff account. Project uploads go to the public Supabase bucket; enquiry records and project data stay in Supabase Postgres. Use Vercel preview URLs for testing before pointing a business domain at the deployment. Free-plan quotas and availability can change; check Vercel and Supabase plan terms and limits before relying on them for live operations.

Project capacities, client references, statuses, contact details, and credentials are sourced from the provided company profile and certificates. Confirm these details and client-name permissions before publishing.
