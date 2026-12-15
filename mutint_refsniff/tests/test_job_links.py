"""An Identify Reference job's log page links to the tab, where its hits are."""

from django.test import TestCase

from mutint_common.job_link_registry import links_for
from mutint_experiment.models import Experiment
from mutint_jobs.models import Job
from mutint_refsniff import tasks
from mutint_refsniff.models import STATUS_FINISHED, STATUS_QUEUED, RefsniffRun


class JobLinksTestCase(TestCase):
    def setUp(self):
        self.experiment = Experiment.objects.create(name="e")
        self.job = Job(task_result_id="r1", task_path=tasks.run_refsniff.module_path)
        self.page = "/refsniff/?experiment_id=%d" % self.experiment.pk

    def test_a_finished_run_links_its_hits(self):
        RefsniffRun.objects.create(experiment=self.experiment, read_file="r.fastq",
                                   status=STATUS_FINISHED, task_result_id="r1")
        self.assertEqual(links_for(self.job)["result"], {"label": "Hits", "url": self.page})

    def test_a_queued_run_links_back_to_the_tab(self):
        RefsniffRun.objects.create(experiment=self.experiment, read_file="r.fastq",
                                   status=STATUS_QUEUED, task_result_id="r1")
        links = links_for(self.job)
        self.assertEqual(links["origin"]["url"], self.page)
        self.assertIsNone(links["result"])
