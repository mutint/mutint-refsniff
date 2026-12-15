"""The links on an Identify Reference job's log page, through core's `job_link_registry`.

The run was started from this plugin's tab, and its hits table is on the same page, so the
one link is to that page, offered as the result once the run is over (core drops an origin
that is the same page). The page still answers once the experiment has a reference and the
tab has left the strip -- with a banner, and the run list.
"""

from django.urls import reverse

from mutint_common.job_link_registry import job_link


def refsniff_job_links(job):
    from mutint_refsniff.models import RefsniffRun

    run = RefsniffRun.objects.filter(task_result_id=job.task_result_id).first()
    if run is None:
        return {}
    page = "%s?experiment_id=%d" % (reverse("refsniff"), run.experiment_id)
    return {
        "origin": job_link("Identify Reference from Reads", page),
        "result": job_link("Hits", page) if run.is_finished else None,
    }
