<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/next.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::next

Advance to next session entry

# Description

    void Yaf_Session::next()

Moves the internal iterator to the next session entry.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Session::next example

</div>

```
<?php
$session = Yaf_Session::getInstance();
$session->start();

$session->set("user_id", 42);
$session->set("lang", "en");

$session->rewind();
echo $session->key(), PHP_EOL;

$session->next();
echo $session->key(), PHP_EOL;
?>

   
```

    user_id
    lang

       

</div>

# See Also

Yaf_Session::current

Yaf_Session::key

Yaf_Session::rewind

Yaf_Session::valid
