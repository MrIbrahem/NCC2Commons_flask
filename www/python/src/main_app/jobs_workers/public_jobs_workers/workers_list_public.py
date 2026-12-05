from __future__ import annotations

from ...jobs.objects import JobData
from .ncc_to_c import ImportNCCommonsFilesWorker, NccFormRequest

jobs_data_for_all_pages: dict[str, JobData] = {
    "ncc_to_c": JobData(
        job_type="ncc_to_c",
        job_name="Import NC Commons Files",
        job_details_template="jobs_templates/public/ncc_to_c.html",
        job_list_template="jobs_templates/public/ncc_to_c/list.html",
        job_class=ImportNCCommonsFilesWorker,
        job_args=[],
        start_confirm_message="",
        description="""
            imports files from <a href="https://nccommons.org"> NC Commons </a> into
            <a href="https://commons.wikimedia.org">Wikimedia Commons</a>.""",
        request_form_handler=NccFormRequest.handle_request_form,
    ),
}

jobs_data_one_page = {}

jobs_data_public = jobs_data_for_all_pages | jobs_data_one_page

__all__ = [
    "jobs_data_for_all_pages",
    "jobs_data_one_page",
    "jobs_data_public",
]
