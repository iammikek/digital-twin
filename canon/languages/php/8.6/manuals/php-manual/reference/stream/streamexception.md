<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamexception.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A StreamException is thrown when a stream operation reports a terminating error and the [`error_mode`](#context.stream.error-mode) stream context option is set to `StreamErrorMode::Exception`.

</div>

<div data-wrapper="1" role="class">

The exception message is the message of the first error of the operation. All errors of the operation are available from StreamException::getErrors.

</div>

> [!NOTE]
> The exception code is an internal number that may change between PHP versions. To identify the error, use the [code](#streamerror.props.code) property of the errors returned by StreamException::getErrors.

# Class synopsis

<div data-wrapper="1" role="class">

StreamException

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

Exception

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# See Also

<div data-wrapper="1" role="class">

StreamError

</div>
