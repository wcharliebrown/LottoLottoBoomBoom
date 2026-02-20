#!/bin/bash
#
# get_winning_numbers.sh
#
# Project: TODO
# Run this from cron like this
# */10 * * * * /home/lott2621/get_winning_numbers.sh
# Instructions:
#  - Duplicate get_winning_numbers.php and customize it.
#  - Duplicate get_winning_numbers.sh(this file). Above the doc root is best.
#  - Edit the duplicate .sh script and change all the TODOs
#  - Don't forget to make the new .sh script executable with chmod +x
#  - Add the new .sh script to cron with cron -e

PHP_SCRIPT_BASENAME="get_winning_numbers.php"
PHP_SCRIPT_WITH_PATH="/home/lott2621/public_html/inc/get_winning_numbers.php"
PHP_BIN_PATH="/home/lott2621/bin/php"

#See if it's already running
numprocesses=`ps aux |grep $PHP_SCRIPT_BASENAME |grep -v grep|wc -l`

# if numprocesses=0 that means it's not already running
if [ $numprocesses -eq 0 ]; then

	# Add an entry to /var/log/messages
	logger "$0: about to start $PHP_SCRIPT_BASENAME script"

	# Run the PHP script
	/bin/nice -n 16 $PHP_BIN_PATH -d max_execution_time=0 -d memory_limit=128M $PHP_SCRIPT_WITH_PATH  > /dev/null 2>&1

	# Add another entry to /var/log/messages
	logger "$0: $PHP_SCRIPT_BASENAME script finished."

else

	# Add an entry to /var/log/messages
	logger "$0 already running"

fi
