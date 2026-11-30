<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor/removeparameter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XSLTProcessor::removeParameter

Remove parameter

# Description

    bool XSLTProcessor::removeParameter(string $namespace, string $name)

Removes a parameter, if set. This will make the processor use the default value for the parameter as specified in the stylesheet.

# Parameters

`namespace`  
The namespace URI of the XSLT parameter.

`name`  
The local name of the XSLT parameter.

# Return Values

# Errors/Exceptions

Throws a ValueError if `namespace` is not empty and `name` uses Clark notation or is a QName.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The `namespace` argument now takes effect; previously it was ignored. A ValueError is now thrown if `namespace` is not empty and `name` uses Clark notation or is a QName. |

# See Also

`XSLTProcessor::setParameter`, `XSLTProcessor::getParameter`
