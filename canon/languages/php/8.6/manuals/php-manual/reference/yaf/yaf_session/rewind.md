<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/rewind.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::rewind

Reset session iterator to first entry

# Description

    void Yaf_Session::rewind()

Rewinds the internal iterator to the first session entry.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Session::rewind example

</div>

```
<?php
$session = Yaf_Session::getInstance();
$session->start();

$session->set("user_id", 42);
$session->set("lang", "en");

foreach ($session as $key => $value) {
    echo "$key => $value", PHP_EOL;
}

// a new foreach implicitly calls rewind() again
foreach ($session as $key => $value) {
    echo "$key => $value", PHP_EOL;
}
?>

   
```

    user_id => 42
    lang => en
    user_id => 42
    lang => en

       

</div>

# See Also

Yaf_Session::current

Yaf_Session::key

Yaf_Session::next

Yaf_Session::valid
