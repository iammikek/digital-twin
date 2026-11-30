<!-- Source: PHP Documentation, php/doc-en, reference/outcontrol/functions/output-reset-rewrite-vars.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

output_reset_rewrite_vars

Reset URL rewriter values

# Description

    bool output_reset_rewrite_vars()

This function removes all rewrite variables previously set by the `output_add_rewrite_var` function.

# Parameters

# Return Values

# Changelog

| Version | Description |
|----|----|
| 7.1.0 | Before PHP 7.1.0, rewrite vars set by `output_add_rewrite_var` use the same Session module trans sid output buffer. Since PHP 7.1.0, dedicated output buffer is used and `output_reset_rewrite_vars` only removes rewrite vars defined by `output_add_rewrite_var`. |

# Examples

<div class="example">

<div class="title">

`output_reset_rewrite_vars` example

</div>

```
<?php
ini_set('url_rewriter.tags', 'a=href');

output_add_rewrite_var('var', 'value');

echo '<a href="file.php">link</a>';
ob_flush();

output_reset_rewrite_vars();
echo '<a href="file.php">link</a>';
?>

    
```

    <a href="file.php?var=value">link</a>
    <a href="file.php">link</a>

        

</div>

# See Also

`output_add_rewrite_var`, `ob_flush`, `ob_list_handlers`, [url_rewriter.tags](#ini.url-rewriter.tags), [url_rewriter.hosts](#ini.url-rewriter.hosts), [session.trans_sid_tags](#ini.session.trans-sid-tags), [session.trans_sid_hosts](#ini.session.trans-sid-hosts)
