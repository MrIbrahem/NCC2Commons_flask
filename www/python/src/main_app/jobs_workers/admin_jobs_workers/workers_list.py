from __future__ import annotations

from ...jobs.objects import JobData
from .admin_job_sample import CollectMainFilesWorker

jobs_data_admins = {
    # DB Jobs
    "admin_job_sample": JobData(
        job_type="admin_job_sample",
        job_name="admin job sample",
        job_class=CollectMainFilesWorker,
        job_details_template="jobs_templates/admin_templates/admin_job_sample/details.html",
        job_list_template="jobs_templates/admin_templates/admin_job_sample/list.html",
        job_args=[],
        start_confirm_message="This will start a background job. Continue?",
        description="""""",
        job_for_admin=True,
    ),
}

__all__ = [
    "jobs_data_admins",
]
