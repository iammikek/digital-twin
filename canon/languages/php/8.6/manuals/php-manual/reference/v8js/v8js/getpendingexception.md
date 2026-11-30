<!-- Source: PHP Documentation, php/doc-en, reference/v8js/v8js/getpendingexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

V8Js::getPendingException

Return pending uncaught Javascript exception

# Description

    V8JsException V8Js::getPendingException()

Returns any pending uncaught Javascript exception as `V8JsException` left from earlier `V8Js::executeString` call(s).

# Parameters

# Return Values

Either `V8JsException` or `null`.
