# Etap 1: Budowanie
FROM node:18-alpine AS build
WORKDIR /app
RUN npm install -g @angular/cli
# W prawdziwym projekcie kopiuje się package.json, tu robimy uproszczony obraz produkcyjny
COPY . .
RUN npm install --legacy-peer-deps
RUN ng build --configuration production

# Etap 2: Serwowanie przez Nginx
FROM nginx:alpine
COPY --from=build /app/dist/frontend /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]