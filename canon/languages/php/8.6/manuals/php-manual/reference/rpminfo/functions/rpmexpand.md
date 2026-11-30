<!-- Source: PHP Documentation, php/doc-en, reference/rpminfo/functions/rpmexpand.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

rpmexpand

Retrieve expanded value of a RPM macro

# Description

    string rpmexpand(string $text)

Retrieve expanded value of a RPM macro.

# Parameters

`text`  
Text with RPM macros to expand.

# Return Values

A `string` with concatenated macro expansions.

# Examples

<div class="example">

<div class="title">

A `rpmexpand` example

</div>

```
<?php
$distro = rpmexpand("%{?fedora:Fedora %{fedora}}%{?rhel:Enterprise Linux %{rhel}}");
print_r($distro);
?>

   
```

    Fedora 41

       

</div>

# See Also

rpmexpandnumeric
