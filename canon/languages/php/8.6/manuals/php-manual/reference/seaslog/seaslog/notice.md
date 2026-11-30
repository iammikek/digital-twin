<!-- Source: PHP Documentation, php/doc-en, reference/seaslog/seaslog/notice.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SeasLog::notice

Record notice log information

# Description

    bool SeasLog::notice(string $message, [array $content], [string $logger])

Record notice log information.

> [!NOTE]
> "NOTICE" - Normal but significant events.Information that is more important than the INFO level during execution.

# Parameters

`message`  
The log message.

`content`  
The \`message\` contain placeholders which implementors replace with values from content array. Sush as \`message\` is \`log info from {NAME}\` and \`content\` is \`array('NAME' =\> neeke)\`, the log information will \`log info from neeke\`.

`logger`  
The \`logger\` cased by the third param would be used right this right now, like a temp logger, when the function SeasLog::setLogger() called in pre content. If \`logger\` NULL or "", SeasLog will use lastest logger setted by SeasLog::setLogger.

# Return Values

Return TRUE on record log information success, FALSE on failure.

# Examples

<div class="example">

<div class="title">

`SeasLog::notice` example

</div>

```
<?php

var_dump(SeasLog::notice('log message'));

//with content
var_dump(SeasLog::notice('log message from {NAME}',array('NAME' => 'neeke')));

//with tmp logger
var_dump(SeasLog::notice('log message from {NAME}',array('NAME' => 'neeke'),'tmp_logger'));

var_dump(SeasLog::getBuffer());

?>

   
```

    bool(true)
    bool(true)
    bool(true)
    array(2) {
      ["/var/log/www/default/20180707.log"]=>
      array(2) {
        [0]=>
        string(81) "2018-07-07 11:45:49 | NOTICE | 73263 | 5b40376d1067c | 1530935149.68 | log message
    "
        [1]=>
        string(92) "2018-07-07 11:45:49 | NOTICE | 73263 | 5b40376d1067c | 1530935149.68 | log message from neeke
    "
      }
      ["/var/log/www/tmp_logger/20180707.log"]=>
      array(1) {
        [0]=>
        string(92) "2018-07-07 11:45:49 | NOTICE | 73263 | 5b40376d1067c | 1530935149.68 | log message from neeke
    "
      }
    }

       

</div>

# See Also

seaslog.default_template

SeasLog::debug

SeasLog::info

SeasLog::warning

SeasLog::error

SeasLog::critical

SeasLog::alert

SeasLog::emergency

SeasLog::log
