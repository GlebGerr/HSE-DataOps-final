{{- define "ml-service-chart.name" -}}
ml-service-chart
{{- end }}

{{- define "ml-service-chart.fullname" -}}
{{ .Release.Name }}-ml-service
{{- end }}