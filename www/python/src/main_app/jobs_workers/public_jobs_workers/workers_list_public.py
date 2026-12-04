from __future__ import annotations

from ...jobs.objects import JobData
from .ncc_to_c import SamplesWorker

jobs_data_for_all_pages: dict[str, JobData] = {
    "ncc_to_c": JobData(
        job_type="ncc_to_c",
        job_name="Extract Files Translations",
        job_details_template="jobs_templates/public/ncc_to_c/details.html",
        job_list_template="jobs_templates/public/ncc_to_c/list.html",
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
