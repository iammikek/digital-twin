<!-- Source: PHP Documentation, php/doc-en, reference/session/sessionidinterface/create-sid.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SessionIdInterface::create_sid

Create session ID

# Description

    string SessionIdInterface::create_sid()

Creates a new session ID.This function is automatically executed when a new session ID needs to be created.

# Parameters

# Return Values

The new session ID. Note that this value is returned internally to PHP for processing.

# See Also

SessionHandler::create_sid
