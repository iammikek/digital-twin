<!-- Source: PHP Documentation, php/doc-en, reference/com/error-handling.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Errors and error handling

This extension will throw instances of the class `com_exception` whenever there is a potentially fatal error reported by COM. All COM exceptions have a well-defined `code` property that corresponds to the HRESULT return value from the various COM operations. You may use this code to make programmatic decisions on how to handle the exception.
