let tags = gh_tags("ferronweb/ferron");
tags.reverse();
for tag in tags {
    if tag.starts_with("2.") {
        rpm.version(tag);
        break;
    }
}
