project pkg {
        arches = ["x86_64"]
	rpm {
		spec = "dracut-strip-trigger.spec"
	}
	labels {
		oglyad_ignore = "no-autoupdate"
	}
}
