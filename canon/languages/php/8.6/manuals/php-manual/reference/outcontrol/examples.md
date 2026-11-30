<!-- Source: PHP Documentation, php/doc-en, reference/outcontrol/examples.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Examples

# Basic usage

<div class="example">

<div class="title">

Output Control example

</div>

```
<?php

ob_start();
echo "Hello\n";

setcookie("cookiename", "cookiedata");

ob_end_flush();

?>

    
```

</div>

In the above example, the output from `echo` would be stored in the output buffer until `ob_end_flush` was called. In the mean time, the call to `setcookie` successfully stored a cookie without causing an error. (Headers cannot normally be sent to the browser after data has already been sent.)

# Output rewrite usage

Since PHP 7.1.0, `output_add_rewrite_var`, `output_reset_rewrite_vars` use dedicated output buffer. i.e. It does not use [trans sid](#ini.session.use-trans-sid) output buffer.

<div class="example">

<div class="title">

Output rewrite example

</div>

```
<?php
// This code works with PHP 7.1.0, 7.0.10, 5.6.25 and up.

// HTTP_HOST is default target host. Set manually to make sample code works.
$_SERVER['HTTP_HOST'] = 'php.net';

// Output rewriter only rewrite form. Add a=href.
// Tags can be specified tag_name=url_attr, e.g. img=src,iframe=src
// No space allowed between settings.
// Form tag is special tag that add hidden input.
ini_set('url_rewriter.tags','a=href,form=');
var_dump(ini_get('url_rewriter.tags'));

// This is added to URL and form
output_add_rewrite_var('test', 'value');
?>
<a href="//php.net/index.php?bug=1234">bug1234</a>
<form action="https://php.net/?bug=1234&edit=1" method="post">
 <input type="text" name="title" />
</form>

    
```

    <a href="//php.net/?bug=1234&test=value">bug1234</a>
    <form action="https://php.net/?bug=1234&edit=1" method="post"><input type="hidden" name="test" value="value" />
     <input type="text" name="title" />
    </form>

        

</div>

Since PHP 7.1.0, output rewrite functions have its own INI settings, [url_rewriter.tags](#ini.url-rewriter.tags) and [url_rewriter.hosts](#ini.url-rewriter.hosts).
