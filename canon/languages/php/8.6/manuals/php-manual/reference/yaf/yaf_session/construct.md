<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::\_\_construct

Constructor of Yaf_Session

# Description

private

Yaf_Session::\_\_construct

The constructor is private: `Yaf_Session` implements the singleton pattern and cannot be instantiated directly. Use Yaf_Session::getInstance to obtain the session instance.

# Parameters

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Session::\_\_construct example

</div>

```
<?php
// The constructor is private, so Yaf_Session cannot be
// instantiated with "new". Access it through the singleton:
$session = Yaf_Session::getInstance();
$session->start();

$session->set("user_id", 42);
echo $session->get("user_id");
?>

   
```

</div>

# See Also

Yaf_Session::getInstance

Yaf_Session::start
