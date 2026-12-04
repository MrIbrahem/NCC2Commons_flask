from __future__ import annotations

from ...jobs.objects import JobData
from .job_sample import SamplesWorker

jobs_data_for_all_pages: dict[str, JobData] = {
    "job_sample": JobData(
        job_type="job_sample",
        job_name="Extract Files Translations",
        job_details_template="jobs_templates/public/job_sample/details.html",
        job_list_template="jobs_templates/public/job_sample/list.html",
        job_class=SamplesWorker,
        job_args=[],
        start_confirm_message="",
        description="",
    ),
}

jobs_data_one_page = {}

jobs_data_public = jobs_data_for_all_pages | jobs_data_one_page

__all__ = [
    "jobs_data_for_all_pages",
    "jobs_data_one_page",
    "jobs_data_public",
]
