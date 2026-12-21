project pkg {
		arches = ["x86_64"]
	rpm {
		spec = "8bitdo-udev-rules.spec"
	}
	labels {
		oglyad_ignore = "no-autoupdate"
	}
}
