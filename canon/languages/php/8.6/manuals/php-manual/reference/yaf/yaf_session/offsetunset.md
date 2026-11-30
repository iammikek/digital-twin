<!-- Source: PHP Documentation, php/doc-en, reference/yaf/yaf_session/offsetunset.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

Yaf_Session::offsetUnset

Remove a session key (ArrayAccess)

# Description

    void Yaf_Session::offsetUnset(mixed $name)

Removes a session key and its value. This method is called when `unset()` is used with array syntax on a session object.

# Parameters

`name`  
The session key to remove.

# Return Values

No value is returned.

# Examples

<div class="example">

<div class="title">

Yaf_Session::offsetUnset example

</div>

```
<?php
$session = Yaf_Session::getInstance();
$session->start();

$session["captcha_code"] = "8X2Q";

// ... after verifying the captcha, drop the one-time code
unset($session["captcha_code"]);

var_dump(isset($session["captcha_code"]));
?>

   
```

    bool(false)

       

</div>

# See Also

Yaf_Session::del

Yaf_Session::offsetGet

Yaf_Session::offsetSet
