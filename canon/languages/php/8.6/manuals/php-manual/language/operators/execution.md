<!-- Source: PHP Documentation, php/doc-en, language/operators/execution.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Execution Operators

PHP supports one execution operator: backticks (``` `` ```). Note that these are not single-quotes! PHP will attempt to execute the contents of the backticks as a shell command; the output will be returned (i.e., it won't simply be dumped to output; it can be assigned to a variable). Use of the backtick operator is identical to `shell_exec`.

<div class="example">

<div class="title">

Backtick Operator

</div>

```
<?php
$output = `ls -al`;
echo "<pre>$output</pre>";
?>

   
```

</div>

> [!NOTE]
> The backtick operator is disabled when `shell_exec` is disabled.

> [!NOTE]
> Unlike some other languages, backticks have no special meaning within double-quoted strings.

## Changelog

| Version | Description |
|----|----|
| 8.5.0 | The backtick operator as an alias for `shell_exec` has been deprecated. |

## See Also

[Program Execution functions](#ref.exec), `popen`, `proc_open`, [Using PHP from the commandline](#features.commandline)
