<!-- Source: PHP Documentation, php/doc-en, language/predefined/variables/env.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

<div data-wrapper="1" role="variable">

\$\_ENV

</div>

<div data-wrapper="1" role="variable">

Environment variables

</div>

# Description

<div data-wrapper="1" role="variable">

An associative `array` of variables passed to the current script via the environment method.

</div>

<div data-wrapper="1" role="variable">

These variables are imported into PHP's global namespace from the environment under which the PHP parser is running. Many are provided by the shell under which PHP is running and different systems are likely running different kinds of shells, a definitive list is impossible. Please see your shell's documentation for a list of defined environment variables.

</div>

<div data-wrapper="1" role="variable">

Other environment variables include the CGI variables, placed there regardless of whether PHP is running as a server module or CGI processor.

</div>

# Examples

<div id="variable.env.basic" class="example" role="variable">

<div class="title">

`$_ENV` example

</div>

```
<?php
echo 'My username is ' .$_ENV["USER"] . '!';
?>

    
```

Assuming "bjori" executes this script

    My username is bjori!

        

</div>

# Notes

# See Also

<div data-wrapper="1" role="variable">

`getenv`, [The filter extension](#book.filter)

</div>
