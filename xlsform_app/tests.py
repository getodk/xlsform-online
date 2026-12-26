from email.message import Message
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
from urllib.parse import quote

from django.test import SimpleTestCase


class DownloadTests(SimpleTestCase):
    def test_download_preserves_attachment_filename(self):
        with TemporaryDirectory() as root, patch('xlsform_app.views.DJANGO_TMP_HOME', root):
            directory = Path(root) / 'example'
            directory.mkdir()
            for filename in ('استمارة الزيارة.xml', 'sample form.xml', 'itemsets.csv'):
                with self.subTest(filename=filename):
                    (directory / filename).write_text('example', encoding='utf-8')
                    response = self.client.get('/downloads/example/' + quote(filename))

                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(response.content, b'example')
                    headers = Message()
                    headers['Content-Disposition'] = response['Content-Disposition']
                    self.assertEqual(headers.get_content_disposition(), 'attachment')
                    self.assertEqual(headers.get_filename(), filename)
