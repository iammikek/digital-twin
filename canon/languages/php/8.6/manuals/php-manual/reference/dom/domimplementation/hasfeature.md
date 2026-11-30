<!-- Source: PHP Documentation, php/doc-en, reference/dom/domimplementation/hasfeature.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMImplementation::hasFeature

Test if the DOM implementation implements a specific feature

# Description

    bool DOMImplementation::hasFeature(string $feature, string $version)

Test if the DOM implementation implements a specific `feature`.

You can find a list of all features in the [Conformance](https://www.w3.org/TR/2000/REC-DOM-Level-2-Core-20001113/introduction.html#ID-Conformance) section of the DOM specification.

# Parameters

`feature`  
The feature to test.

`version`  
The version number of the `feature` to test. In level 2, this can be either `2.0` or `1.0`.

# Return Values

# Changelog

| Version | Description |
|----|----|
| 8.0.0 | Calling this function statically will now throw an `Error`. Previously, an `E_DEPRECATED` was raised. |

# Examples

<div class="example">

<div class="title">

Testing your DOM Implementation

</div>

```
<?php

$features = array(
  'Core'           => 'Core module',
  'XML'            => 'XML module',
  'HTML'           => 'HTML module',
  'Views'          => 'Views module',
  'Stylesheets'    => 'Style Sheets module',
  'CSS'            => 'CSS module',
  'CSS2'           => 'CSS2 module',
  'Events'         => 'Events module',
  'UIEvents'       => 'User interface Events module',
  'MouseEvents'    => 'Mouse Events module',
  'MutationEvents' => 'Mutation Events module',
  'HTMLEvents'     => 'HTML Events module',
  'Range'          => 'Range module',
  'Traversal'      => 'Traversal module'
);

$implementation = new DOMImplementation;

foreach ($features as $key => $name) {
  if ($implementation->hasFeature($key, '2.0')) {
    echo "Has feature $name\n";
  } else {
    echo "Missing feature $name\n";
  }
}

?>

   
```

</div>

# See Also

DOMNode::isSupported
