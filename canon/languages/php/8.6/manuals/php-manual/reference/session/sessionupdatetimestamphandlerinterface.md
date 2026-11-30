<!-- Source: PHP Documentation, php/doc-en, reference/session/sessionupdatetimestamphandlerinterface.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`SessionUpdateTimestampHandlerInterface` is an interface which defines optional methods for creating a custom session handler. In order to pass a custom session handler to `session_set_save_handler` using its OOP invocation, the class can implement this interface.

</div>

<div data-wrapper="1" role="class">

Note that the callback methods of classes implementing this interface are designed to be called internally by PHP and are not meant to be called from user-space code.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SessionUpdateTimestampHandlerInterface

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>
