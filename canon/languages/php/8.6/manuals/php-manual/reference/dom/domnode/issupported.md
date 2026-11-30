<!-- Source: PHP Documentation, php/doc-en, reference/dom/domnode/issupported.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

DOMNode::isSupported

Checks if feature is supported for specified version

# Description

    bool DOMNode::isSupported(string $feature, string $version)

Checks if the asked `feature` is supported for the specified `version`.

# Parameters

`feature`  
The feature to test. See the example of DOMImplementation::hasFeature for a list of features.

`version`  
The version number of the `feature` to test.

# Return Values

# See Also

DOMImplementation::hasFeature
