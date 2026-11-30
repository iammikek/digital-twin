<!-- Source: PHP Documentation, php/doc-en, reference/xsl/xsltprocessor/getparameter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

XSLTProcessor::getParameter

Get value of a parameter

# Description

    string XSLTProcessor::getParameter(string $namespace, string $name)

Gets a parameter if previously set by `XSLTProcessor::setParameter`.

# Parameters

`namespace`  
The namespace URI of the XSLT parameter.

`name`  
The local name of the XSLT parameter.

# Return Values

The value of the parameter (as a string), or `false` if it's not set.

# Errors/Exceptions

Throws a ValueError if `namespace` is not empty and `name` uses Clark notation or is a QName.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | The `namespace` argument now takes effect; previously it was ignored. A ValueError is now thrown if `namespace` is not empty and `name` uses Clark notation or is a QName. |

# See Also

`XSLTProcessor::setParameter`, `XSLTProcessor::removeParameter`
