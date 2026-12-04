```
src/
│
├── main_app/
│   │
│   ├── api_services/
│   │   │
│   │   ├── clients/
│   │   │   │
│   │   │   ├── toolforge/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── toolforge_api_jobs_types.py
│   │   │   │   ├── toolforge_api_service.py
│   │   │   │   ├── toolforge_api_types.py
│   │   │   │   ├── toolforge_jobs_api_service.py
│   │   │   │   └── toolforge_jobs_api_service_tests.py
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   ├── category_members_api.py
│   │   │   ├── commons_client.py
│   │   │   ├── http_client.py
│   │   │   ├── http_client_helper.py
│   │   │   └── objects.py
│   │   │
│   │   ├── files_service/
│   │   │   ├── __init__.py
│   │   │   ├── exceptions.py
│   │   │   ├── objects.py
│   │   │   ├── save_file.py
│   │   │   ├── service.py
│   │   │   └── uploader.py
│   │   │
│   │   ├── mwclient_page/
│   │   │   ├── __init__.py
│   │   │   ├── mwclient_error.py
│   │   │   └── mwclient_wraper.py
│   │   │
│   │   ├── wiki_clients/
│   │   │   ├── __init__.py
│   │   │   └── wikisite_client.py
│   │   │
│   │   └── __init__.py
│   │
│   ├── app_services/
│   │   │
│   │   ├── toolforge_views_service/
│   │   │   │
│   │   │   ├── job/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── job_form.py
│   │   │   │   └── validated_job.py
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   ├── toolforge_jobs_mapping.py
│   │   │   ├── toolforge_jobs_service.py
│   │   │   └── toolforge_mapping.py
│   │   │
│   │   └── __init__.py
│   │
│   ├── cli/
│   │   └── __init__.py
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   ├── classes.py
│   │   └── flask_config.py
│   │
│   ├── core/
│   │   │
│   │   ├── auth/
│   │   │   ├── __init__.py
│   │   │   ├── auth_exceptions.py
│   │   │   ├── auth_service.py
│   │   │   ├── current_user.py
│   │   │   ├── current_user_resolver.py
│   │   │   ├── flow.py
│   │   │   ├── mapping.py
│   │   │   └── token_manager.py
│   │   │
│   │   ├── cookies/
│   │   │   ├── __init__.py
│   │   │   ├── cookie_header_client.py
│   │   │   └── signing.py
│   │   │
│   │   ├── extensions/
│   │   │   ├── __init__.py
│   │   │   └── csrf_protect.py
│   │   │
│   │   ├── __init__.py
│   │   ├── crypto.py
│   │   ├── jinja_filters.py
│   │   └── rate_limit.py
│   │
│   ├── database/
│   │   │
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── base.py
│   │   │   ├── jobs.py
│   │   │   ├── settings.py
│   │   │   └── users.py
│   │   │
│   │   ├── services/
│   │   │   │
│   │   │   ├── utils/
│   │   │   │   ├── __init__.py
│   │   │   │   └── retry_on_disconnect.py
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   ├── admin_service.py
│   │   │   ├── crud_service.py
│   │   │   ├── jobs_service.py
│   │   │   ├── settings_service.py
│   │   │   ├── user_token_service.py
│   │   │   └── users_service.py
│   │   │
│   │   ├── __init__.py
│   │   ├── create_helper.py
│   │   ├── db_base.py
│   │   ├── db_builder.py
│   │   └── exceptions.py
│   │
│   ├── decorators/
│   │   ├── __init__.py
│   │   ├── admin_decorators.py
│   │   └── auth_decorators.py
│   │
│   ├── jobs/
│   │   │
│   │   ├── backends/
│   │   │   ├── __init__.py
│   │   │   ├── backend_registry.py
│   │   │   ├── base.py
│   │   │   ├── thread_backend.py
│   │   │   ├── thread_cancel_registry.py
│   │   │   └── toolforge_backend.py
│   │   │
│   │   ├── jobs_lifetime/
│   │   │   ├── __init__.py
│   │   │   ├── job_creator.py
│   │   │   ├── jobs_canceller.py
│   │   │   ├── jobs_starter.py
│   │   │   └── reconcile.py
│   │   │
│   │   ├── __init__.py
│   │   ├── base_worker.py
│   │   ├── cli_jobs.py
│   │   ├── job_executor.py
│   │   ├── job_user.py
│   │   ├── jobs_files_service.py
│   │   ├── objects.py
│   │   ├── registry.py
│   │   ├── shared_objects.py
│   │   └── utils.py
│   │
│   ├── jobs_workers/
│   │   │
│   │   ├── admin_jobs_workers/
│   │   │   │
│   │   │   ├── admin_job_sample/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── objects.py
│   │   │   │   └── worker.py
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   └── workers_list.py
│   │   │
│   │   ├── public_jobs_workers/
│   │   │   │
│   │   │   ├── ncc_to_c/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── objects.py
│   │   │   │   └── worker.py
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   └── workers_list_public.py
│   │   │
│   │   ├── __init__.py
│   │   └── workers_lists.py
│   │
│   ├── parsers/
│   │   │
│   │   ├── wtp_mapping/
│   │   │   ├── __init__.py
│   │   │   ├── wtp_refs.py
│   │   │   ├── wtp_refs_temps.py
│   │   │   └── wtp_temps.py
│   │   │
│   │   ├── __init__.py
│   │   ├── shared_wtp.py
│   │   └── template_editor.py
│   │
│   ├── routes/
│   │   │
│   │   ├── admin/
│   │   │   │
│   │   │   ├── views/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── admins.py
│   │   │   │   ├── errors_route.py
│   │   │   │   ├── settings.py
│   │   │   │   ├── toolforge_jobs_view.py
│   │   │   │   └── users.py
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   ├── admin_panel.py
│   │   │   ├── admin_routes_registrar.py
│   │   │   ├── admin_sidebar.py
│   │   │   ├── decorators.py
│   │   │   ├── flask_admin_panel.py
│   │   │   └── flask_admin_panel_models.py
│   │   │
│   │   ├── public/
│   │   │   │
│   │   │   ├── views/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── auth_route.py
│   │   │   │   ├── main_route.py
│   │   │   │   ├── mapping.py
│   │   │   │   └── profile_view.py
│   │   │   │
│   │   │   ├── __init__.py
│   │   │   ├── datatable_ajax_helper.py
│   │   │   ├── public_routes_registrar.py
│   │   │   ├── routes_utils.py
│   │   │   ├── shared_jobs_registrar.py
│   │   │   └── shared_jobs_routes.py
│   │   │
│   │   ├── __init__.py
│   │   ├── error_pages.py
│   │   ├── objects.py
│   │   └── routes_factory.py
│   │
│   ├── templates_markups/
│   │   │
│   │   ├── navbar/
│   │   │   ├── __init__.py
│   │   │   ├── mapping.py
│   │   │   └── nav_bar.py
│   │   │
│   │   ├── sidebar/
│   │   │   ├── __init__.py
│   │   │   ├── mapping.py
│   │   │   └── sidebar.py
│   │   │
│   │   ├── __init__.py
│   │   ├── navbar.py
│   │   └── navbar_list.py
│   │
│   ├── __init__.py
│   ├── app_factory.py
│   └── logger_config.py
│
├── static/
│   │
│   ├── css/
│   │   ├── navbar.css
│   │   ├── sidebar-desktop.css
│   │   ├── sidebar-mobile.css
│   │   └── style.css
│   │
│   ├── js/
│   │   │
│   │   ├── data_table_ajax/
│   │   │   ├── macros.js
│   │   │   └── table.js
│   │   │
│   │   ├── auto-refresh.js
│   │   ├── autocomplete.js
│   │   ├── card-tools.js
│   │   ├── dark-mode.js
│   │   └── sidebar.js
│   │
│   └── favicon.ico
│
├── templates/
│   │
│   ├── _macros/
│   │   ├── _jobs_macros/temp.html
│   │   ├── compare_forms.html
│   │   └── forms.html
│   │
│   ├── admin/
│   │   ├── base.html
│   │   └── index_with_sidebar.html
│   │
│   ├── admins/
│   │   │
│   │   ├── toolforge_jobs/
│   │   │   ├── _job_actions.html
│   │   │   ├── images.html
│   │   │   ├── index.html
│   │   │   ├── job_details.html
│   │   │   ├── job_form.html
│   │   │   ├── job_logs.html
│   │   │   └── quotas.html
│   │   │
│   │   ├── _sidebar.html
│   │   ├── admin.html
│   │   ├── admins.html
│   │   ├── base1.html
│   │   ├── coordinators.html
│   │   ├── errors.html
│   │   ├── index.html
│   │   ├── popup_action.html
│   │   ├── settings.html
│   │   ├── template_edit.html
│   │   ├── templates.html
│   │   ├── templates_need_update.html
│   │   └── users.html
│   │
│   ├── jobs_templates/
│   │   │
│   │   ├── _ajax_templates/
│   │   │   └── _ajax_table.html
│   │   │
│   │   ├── _help_templates/
│   │   │   ├── _job_summary.html
│   │   │   ├── _jobs_actions.html
│   │   │   ├── _skipped_table.html
│   │   │   └── shared_details.html
│   │   │
│   │   ├── admin_templates/
│   │   │   │
│   │   │   ├── admin_job_sample/
│   │   │   │   ├── details.html
│   │   │   │   └── list.html
│   │   │   │
│   │   │   ├── base_details.html
│   │   │   └── base_list.html
│   │   │
│   │   ├── public/
│   │   │   │
│   │   │   └── ncc_to_c/
│   │   │       ├── details.html
│   │   │       └── list.html
│   │   │
│   │   ├── _list_table.html
│   │   ├── base_details.html
│   │   ├── base_details_public.html
│   │   ├── base_list.html
│   │   └── base_list_public.html
│   │
│   ├── _macros/temp.html
│   ├── _navbar.html
│   ├── base.html
│   ├── error.html
│   ├── index.html
│   ├── index_db_error.html
│   └── profile.html
│
├── __init__.py
├── app.py
├── bootstrap.py
├── logging_setup.py
└── uwsgi.ini

```
