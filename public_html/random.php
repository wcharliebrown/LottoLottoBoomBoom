<?php
echo json_encode(['random'=>base64_encode(random_bytes(16))]);
exit();