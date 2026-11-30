<!-- Source: PHP Documentation, php/doc-en, reference/misc/functions/highlight-string.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

highlight_string

Syntax highlighting of a string

# Description

    string highlight_string(string $string, [bool $return = false])

Outputs or returns html markup for a syntax highlighted version of the given PHP code using the colors defined in the built-in syntax highlighter for PHP.

# Parameters

`string`  
The PHP code to be highlighted. This should include the opening tag.

`return`  
Set this parameter to `true` to make this function return the highlighted code.

# Return Values

If `return` is set to `true`, returns the highlighted code as a string instead of printing it out. Otherwise, it will return `true`.

# Changelog

| Version | Description                                            |
|---------|--------------------------------------------------------|
| 8.4.0   | Return type changed from `stringbool` to `stringtrue`. |
| 8.3.0   | The resulting HTML has changed.                        |

# Examples

<div class="example">

<div class="title">

`highlight_string` example

</div>

```
<?php
highlight_string('<?php phpinfo(); ?>');
?>

    
```

    <code><span style="color: #000000">
    <span style="color: #0000BB">&lt;?php phpinfo</span><span style="color: #007700">(); </span><span style="color: #0000BB">?&gt;</span>
    </span>
    </code>

        

    <pre><code style="color: #000000"><span style="color: #0000BB">&lt;?php phpinfo</span><span style="color: #007700">(); </span><span style="color: #0000BB">?&gt;</span></code></pre>

        

</div>

# Notes

The HTML markup generated is subject to change.

# See Also

`highlight_file`, [Highlighting INI directives](#ini.syntax-highlighting)
